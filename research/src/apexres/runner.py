"""Run engine: one run = one configuration x one data mode x one cost multiplier on the development period.

Only the development period (2000-01 .. 2017-12) is ever loaded; hold-out data is not in memory."""
from __future__ import annotations

import contextlib
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from . import COST_MODEL_ID, LABEL, PROTOCOL_VERSION, config, daily, monthly, portfolio, sim
from . import indicators as ind
from . import metrics as mt
from .data import DEV_END, DEV_START, Panel, load_panel, resample
from .paths import ROOT

SEED = 20261130
PO_APPROVAL_REF = ("https://github.com/vadimvvlasov/apex-investment-hub-app/issues/9 — PO answers at G1, "
                   "answer 1: protocol pr-0.3 approved (2026-11-30)")
MONTHLY_FOLDS = [("2006-01-01", "2009-12-31"), ("2010-01-01", "2013-12-31"), ("2014-01-01", "2017-12-31")]
DAILY_FOLDS = [("2008-01-01", "2009-12-31"), ("2010-01-01", "2011-12-31"), ("2012-01-01", "2013-12-31"),
               ("2014-01-01", "2015-12-31"), ("2016-01-01", "2017-12-31")]
EVENT_PRIMARY = {"event_p": "exc_12m", "event_b": "exc_12m", "event_f": "exc_60d"}


def ulid() -> str:
    alphabet = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
    n = (int(time.time() * 1000) << 80) | int.from_bytes(os.urandom(10), "big")
    return "".join(alphabet[(n >> (5 * i)) & 31] for i in reversed(range(26)))


def code_version() -> dict:
    def g(*a):
        return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return {"commit": g("rev-parse", "HEAD"), "dirty": bool(g("status", "--porcelain", "--", "."))}


def env_info() -> dict:
    lock = ROOT / "uv.lock"
    return {"python": sys.version.split()[0],
            "uv_lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest() if lock.exists() else None}


def _ticker_half(t: str) -> int:
    return int(hashlib.sha1(t.encode()).hexdigest(), 16) % 2


def _jsonable(o):
    if isinstance(o, dict):
        return {str(k): _jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jsonable(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


class Ctx:
    """Per adjustment mode: panel plus caches of every derived array (keyed by the params that matter)."""

    def __init__(self, panel: Panel):
        self.p = panel
        self.T = len(panel.dates)
        self.mo = resample(panel, "M")
        self.wk = resample(panel, "W")
        self._c: dict = {}
        self.t0 = panel.pos(DEV_START)
        self.first_dec = int(np.searchsorted(self.mo.end_dates, DEV_START))
        self.last_dec = len(self.mo.end_pos) - 1
        sp = panel.bench["SP500_PRICE"]
        self.b_open, self.b_close = sp[0], sp[3]

    def get(self, key, fn):
        if key not in self._c:
            self._c[key] = fn()
        return self._c[key]

    def _evict(self, tag, keep, new_key):
        """Bound memory of large per-config caches (flag arrays are ~36 MB each); results are unchanged."""
        if new_key in self._c:
            return
        ks = [k for k in self._c if isinstance(k, tuple) and k and k[0] == tag]
        for k in ks[: max(0, len(ks) - keep + 1)]:
            del self._c[k]

    # ---- cached building blocks
    def elig(self, hist):
        return self.get(("elig", hist), lambda: daily.eligibility(self.p, hist))

    def elig_m(self, hist):
        return self.get(("elig_m", hist), lambda: self.elig(hist)[:, self.mo.end_pos])

    def p1(self, n, c):
        key = ("p1", n, c["hist_years"], c["p1_move"], c["p1_dur"], c["p1_dd"], c["p1_r2"])
        r2 = -1.0 if c["p1_r2"] is None else float(c["p1_r2"])
        return self.get(key, lambda: monthly.phase1_flags(
            self.mo.C, n, int(c["hist_years"] * 12), c["p1_move"] / 100.0, int(c["p1_dur"]), c["p1_dd"] / 100.0, r2))

    def base(self, n, w):
        return self.get(("base", n, w), lambda: monthly.base_arrays(self.mo.H, self.mo.L, n, w / 100.0))

    def base_ok(self, c):
        n = c["base_n"]
        bh, bl, wok = self.base(n, c["base_width"])
        return bh, bl, wok & self.p1(n, c)

    def chk(self):
        return self.get("chk", lambda: daily.checklist(self.p, self.wk))

    def sig(self):
        return self.get("sig", lambda: daily.breakout_signal(self.p))

    def wkend(self):
        return self.get("wkend", lambda: daily.week_end_flags(self.p))

    def sma50(self):
        return self.get("sma50", lambda: ind.sma(self.p.C, 50))

    def dlow(self):
        return self.get("dlow", lambda: ind.shift(ind.rmin(self.p.L, 20)))

    def atr(self, period, method):
        return self.get(("atr", period, method), lambda: ind.atr(self.p.H, self.p.L, self.p.C, period, method))

    def regime(self, method, x):
        return self.get(("reg", method, x if method == "breadth" else 0), lambda: daily.regime_ok(self.p, method, x))

    def pyhl(self):
        return self.get("pyhl", lambda: daily.pyhl_gate(self.p, self.mo))

    def flags(self, c):
        key = ("flags", c["hist_years"], c["pole_len"], c["pole_gain"], c["retr"], c["flag_dur"], c["flag_vol"])
        vx = -1.0 if c["flag_vol"] is None else float(c["flag_vol"])
        self._evict("flags", keep=6, new_key=key)
        return self.get(key, lambda: daily.flag_breaks(
            self.p.H, self.p.L, self.p.C, self.p.V, int(c["pole_len"]), c["pole_gain"] / 100.0, c["retr"] / 100.0,
            int(c["flag_dur"]), vx, self.elig(c["hist_years"])))

    def b_events(self, c):
        keys = ("hist_years", "p1_move", "p1_dur", "p1_dd", "p1_r2", "base_n", "base_width", "basis", "buffer",
                "closes", "vol_mult", "ath", "strength", "invalid")
        key = ("bev",) + tuple(c[k] for k in keys)

        def f():
            bh, bl, ok = self.base_ok(c)
            return monthly.breakout_events(
                self.mo.C, self.mo.H, self.mo.L, self.mo.V, ok, bh, bl, c["base_n"], c["basis"] == "close",
                c["buffer"] / 100.0, c["closes"], -1.0 if c["vol_mult"] is None else float(c["vol_mult"]),
                bool(c["ath"]), -1.0 if c["strength"] is None else float(c["strength"]), c["invalid"] == "midpoint",
                self.elig_m(c["hist_years"]), self.first_dec, self.last_dec)
        return self.get(key, f)

    def bench_equity(self):
        def f():
            out = {}
            tr = self.p.bench.get("SP500_TR")
            if tr is not None:
                out["sp500_tr"] = tr[3] / tr[3][self.t0 - 1]
            C = self.p.C
            with np.errstate(invalid="ignore", divide="ignore"):
                r = C[:, 1:] / C[:, :-1] - 1.0
            ew = np.nanmean(np.where(np.isfinite(r), r, np.nan), axis=0)
            ew = np.r_[0.0, np.nan_to_num(ew)]
            eq = np.cumprod(1.0 + ew)
            out["ew_u0"] = eq / eq[self.t0 - 1]
            return out
        return self.get("bench_eq", f)


class Engine:
    def __init__(self, snapshot_dir: Path, check_hash: bool = True):
        self.snapshot_dir = Path(snapshot_dir)
        self.check_hash = check_hash
        self.ctx: dict[str, Ctx] = {}
        self.manifest = json.loads((self.snapshot_dir / "manifest.json").read_text())
        self.quality = json.loads((self.snapshot_dir / "quality_report.json").read_text())
        self.evaluated: dict[str, int] = {}
        self.timings: dict[str, float] = {}
        # A0.6c hooks (defaults keep A0.6b behaviour and hashes unchanged)
        self.protocol_version = PROTOCOL_VERSION
        self.po_approval_ref = PO_APPROVAL_REF
        self.extra_manifest: dict = {}
        self.entry_mask: np.ndarray | None = None  # (N, T) bool; entries allowed only where True
        self.last_replay: dict | None = None
        # A0.6f hooks (all None / False = A0.6b / A0.6c behaviour and hashes unchanged)
        self.priority_override: np.ndarray | None = None  # (N,) per-ticker priority replacing the sha1 priority
        self.order_key_fn = None  # (ctx, candidates DataFrame) -> float key per candidate, ascending = accepted first
        self.no_cash = False  # S5 descriptive upper bound: cash constraint removed
        self.last_candidates: pd.DataFrame | None = None
        # A0.6g hook (None = unchanged behaviour and hashes): (sorted candidate DataFrame) -> ascending row positions to replay
        self.subset_fn = None

    @contextlib.contextmanager
    def stage(self, name):
        t = time.time()
        yield
        self.timings[name] = self.timings.get(name, 0.0) + time.time() - t

    def context(self, mode: str) -> Ctx:
        if mode not in self.ctx:
            self.ctx[mode] = Ctx(load_panel(self.snapshot_dir, mode, check_hash=self.check_hash))
        return self.ctx[mode]

    # ------------------------------------------------------------------ run
    def run(self, spec: dict, keep_trades: bool = True) -> dict:
        c = spec["params"]
        with self.stage("load_panel"):
            ctx = self.context(c["mode"])
        ctx.p.assert_mode(c["mode"])  # mixed inputs -> MixedModeError
        t_start = time.time()
        k = config.kind(spec["block"])
        if k == "portfolio":
            metrics, trades = self._portfolio(ctx, c)
        else:
            metrics, trades = self._events(ctx, c, k, spec), None
        self.evaluated[spec["block"]] = self.evaluated.get(spec["block"], 0) + 1
        metrics = _jsonable(metrics)
        blob = json.dumps(metrics, sort_keys=True).encode()
        h = hashlib.sha256(blob)
        if trades is not None:
            h.update(pd.util.hash_pandas_object(trades, index=False).to_numpy().tobytes())
        man = self._manifest(spec, ctx, h.hexdigest(), time.time() - t_start)
        # multiple-testing disclosure only: a per-process counter, order dependent, so NEVER part of output_hash
        man["configs_evaluated_in_block_so_far"] = self.evaluated[spec["block"]]
        return {"manifest": man, "metrics": metrics, "trades": trades if keep_trades else None}

    def _manifest(self, spec, ctx, out_hash, secs):
        m = self.manifest
        return {
            "run_id": ulid(), "run_no": spec.get("run_no"), "label_run": spec["label"],
            "protocol_version": self.protocol_version, "po_approval_ref": self.po_approval_ref,
            "strategy_profile_version": f"research-only/{self.protocol_version}/{spec['block']}",
            "block": spec["block"], "parameter_set": spec["params"],
            "data_snapshot_id": m["data_snapshot_id"], "data_snapshot_hash": m["data_snapshot_hash"],
            "data_provider": m["data_provider"], "provider_version": m["provider_version"],
            "adjustment_mode": spec["params"]["mode"],
            "as_of": {"fetch_time_utc": m["fetch_time_utc"], "last_completed_bar": m["last_completed_bar"],
                      "panel_end": str(ctx.p.dates[-1].date())},
            "universe_id": m["universe"], "benchmarks": ["SP500_PRICE", "SP500_TR", "ew_u0"],
            "periods": {"warmup": f"{ctx.p.dates[0].date()}..1999-12-31", "development": "2000-01-01..2017-12-31",
                        "monthly_folds": MONTHLY_FOLDS, "daily_folds": DAILY_FOLDS,
                        "holdout": "NOT OPENED (2018-01..; not loaded)"},
            "cost_model_id": COST_MODEL_ID, "cost_multiplier": spec["params"]["cost_mult"],
            "code_version": code_version(), "environment": env_info(), "seed": SEED,
            "data_quality": {"coverage": self.quality["coverage"], "totals": self.quality["totals"],
                             "excluded_instruments": self.quality["excluded_instruments"]},
            "snapshot_complete": m["complete"], "coverage_statement": m["coverage_statement"],
            "label": LABEL, "output_hash": out_hash, "run_seconds": round(secs, 3),
            **self.extra_manifest,
        }

    # ------------------------------------------------------------------ events
    @staticmethod
    def _fold_windows(folds):
        """dev, validation folds, and the expanding train window before each fold (walk-forward, §4.3)."""
        w = {"dev": (DEV_START, DEV_END)}
        for i, (a, b) in enumerate(folds):
            w[f"fold{i + 1}"] = (pd.Timestamp(a), pd.Timestamp(b))
            w[f"train{i + 1}"] = (DEV_START, pd.Timestamp(a) - pd.Timedelta(days=1))
        return w

    def _windows_m(self, ctx):
        return self._fold_windows(MONTHLY_FOLDS)

    def _events(self, ctx: Ctx, c, kind, spec) -> dict:
        p, mo = ctx.p, ctx.mo
        if kind == "event_p":
            bh, bl, ok = ctx.base_ok(c)
            ks, js = monthly.base_events(ok, c["base_n"], ctx.elig_m(c["hist_years"]), ctx.first_dec, ctx.last_dec)
            inv = np.full(len(ks), -1)
            dec = mo.end_pos[js]
            hb = self._month_h(mo, js, dec)
            cols = (3, 6, 12)
            unit = "m"
        elif kind == "event_b":
            ks, js, _bi, inv = ctx.b_events(c)
            dec = mo.end_pos[js]
            hb = self._month_h(mo, js, dec)
            cols = (3, 6, 12)
            unit = "m"
        else:
            fb, _pv = ctx.flags(c)
            ks, dec = np.nonzero(fb)
            ks, dec = ks.astype(np.int64), dec.astype(np.int64)
            keep = (dec >= ctx.t0)
            ks, dec = ks[keep], dec[keep]
            js, inv = dec, np.full(len(ks), -1)
            hb = np.tile(np.array([20, 60], dtype=np.int64), (len(ks), 1))
            cols = (20, 60)
            unit = "d"
        ret, exc, mfe, mae = monthly.outcomes(p.O, p.H, p.L, p.C, ctx.b_open, ctx.b_close, ks, dec, hb)
        df = pd.DataFrame({"tk": ks, "dec_pos": dec})
        df["date"] = p.dates[dec]
        for i, h in enumerate(cols):
            s = f"{h}{unit}"
            df[f"ret_{s}"], df[f"exc_{s}"], df[f"mfe_{s}"], df[f"mae_{s}"] = ret[:, i], exc[:, i], mfe[:, i], mae[:, i]
        if kind == "event_b":
            for h in cols:
                fut_known = (js + h) <= ctx.last_dec
                fail = ((inv >= 0) & (inv - js <= h)).astype(float)
                fail[(inv < 0) & ~fut_known] = np.nan
                df[f"fail_{h}m"] = fail
        names = np.array(p.tickers)[df["tk"].to_numpy()]
        df["half"] = [_ticker_half(t) for t in names]
        horizon_cols = {f"fwd_{h}{unit}_exc": f"exc_{h}{unit}" for h in cols}
        primary = EVENT_PRIMARY[kind]
        wins = self._windows_m(ctx) if unit == "m" else self._windows_d(ctx)
        cells = {}
        for wn, (a, b) in wins.items():
            sel = df[(df["date"] >= a) & (df["date"] <= b)]
            cells[wn] = mt.event_cell(sel, horizon_cols, primary, SEED)
            if wn == "dev":
                for hh in (0, 1):
                    cells[f"half{'AB'[hh]}"] = mt.event_cell(sel[sel["half"] == hh], horizon_cols, primary, SEED)
        n_all = len(df)
        return {"kind": kind, "events_total": n_all, "primary": primary, "cells": cells,
                "exploratory_monthly": False, "label": LABEL}

    def _windows_d(self, ctx):
        return self._fold_windows(DAILY_FOLDS)

    @staticmethod
    def _month_h(mo, js, dec):
        hb = np.full((len(js), 3), 10**9, dtype=np.int64)
        Tm = len(mo.end_pos)
        for i, h in enumerate((3, 6, 12)):
            okh = js + h < Tm
            hb[okh, i] = mo.end_pos[np.minimum(js + h, Tm - 1)][okh] - dec[okh]
        return hb

    # ------------------------------------------------------------------ portfolio
    def signals(self, ctx: Ctx, c) -> dict:
        """Decision-time signal arrays for a configuration (also used by the integrity checks)."""
        ks, js, bi, inv = ctx.b_events(c)
        N = ctx.p.n
        order = np.lexsort((js, ks))
        ks, js, inv = ks[order], js[order], inv[order]
        brk = np.full((N, sim.MAXE), -1, dtype=np.int64)
        ivp = np.full((N, sim.MAXE), ctx.T, dtype=np.int64)
        cnt = np.zeros(N, dtype=int)
        for k, j, v in zip(ks, js, inv):
            if cnt[k] >= sim.MAXE:
                raise RuntimeError("MAXE overflow")
            brk[k, cnt[k]] = ctx.mo.end_pos[j]
            ivp[k, cnt[k]] = ctx.mo.end_pos[v] if v >= 0 else ctx.T
            cnt[k] += 1
        fb, _ = ctx.flags(c)
        elig = ctx.elig(c["hist_years"])
        if self.entry_mask is not None:
            assert self.entry_mask.shape == elig.shape
            elig = elig & self.entry_mask
            fb = fb & self.entry_mask
        gate = np.tile(ctx.regime(c["regime"], c["breadth_x"])[None, :], (N, 1))
        if c["pyhl"]:
            gate &= ctx.pyhl()
        return dict(brk=brk, inval=ivp, elig=elig, chk=ctx.chk(), sig=ctx.sig(), flagbrk=fb,
                    gate=gate, n_events=int(len(ks)))

    def _simulate(self, ctx: Ctx, c, s: dict):
        m = c["exit_model"]
        use_trail = m in (1, 4, 5)
        sma_k = c["sma_closes"] if m in (2, 4) else 0
        donch = c["donch_breaks"] if m in (3, 5) else 0
        p = ctx.p
        return sim.simulate_all(
            p.O, p.H, p.L, p.C, s["elig"], s["chk"], s["sig"], s["flagbrk"], s["gate"],
            ctx.atr(c["atr_period"], c["atr_method"]), ctx.sma50(), ctx.dlow(), ctx.wkend(), s["brk"], s["inval"],
            int(c["sig_count"]), float(c["offset"]), 0 if c["fill"] == "stop" else 1, int(c["expiry"]),
            c["definition"] == "A", float(c["atr_mult"]), use_trail, c["trail_ref"] == "close",
            c["cadence"] == "weekly", c["trigger"] == "intraday", int(sma_k), int(donch),
            {"none": 0, "target": 1, "flag": 2}[c["addon"]])

    def _portfolio(self, ctx: Ctx, c):
        p = ctx.p
        with self.stage("signals"):
            s = self.signals(ctx, c)
        with self.stage("simulate"):
            out = self._simulate(ctx, c, s)
        leg, ep, fillp, st0, xp, xpx, rsn, mae, mfe, camp, sb, paths, ntr = out
        sel = leg >= 0
        tkk, slot = np.nonzero(sel)
        T = ctx.T
        t = pd.DataFrame({"tk": tkk, "leg": leg[sel].astype(np.int64), "ep": ep[sel], "fill": fillp[sel],
                          "st0": st0[sel], "xp": xp[sel], "xpx": xpx[sel], "rsn": rsn[sel].astype(np.int64),
                          "camp": camp[sel], "sb": sb[sel], "mae_r": mae[sel], "mfe_r": mfe[sel]})
        # same-day ties: fixed pseudo-random ticker priority (sha1 of the symbol), not alphabetical order
        prio = np.array([int(hashlib.sha1(x.encode()).hexdigest()[:8], 16) for x in p.tickers])
        if self.priority_override is not None:
            prio = self.priority_override
        t["prio"] = prio[t["tk"].to_numpy()]
        if self.order_key_fn is None:
            t = t.sort_values(["ep", "prio", "leg"], kind="stable").drop(columns="prio").reset_index(drop=True)
        else:
            t["okey"] = np.asarray(self.order_key_fn(ctx, t), dtype=float)
            t = t.sort_values(["ep", "okey", "prio", "leg"], kind="stable").drop(columns=["prio", "okey"]).reset_index(drop=True)
        if self.subset_fn is not None:
            t = t.iloc[np.asarray(self.subset_fn(t), dtype=np.int64)].reset_index(drop=True)
        n_camp = ctx.p.n * sim.MAXE
        res = {}
        _tr = time.time()
        for name, cm in (("net", float(c["cost_mult"])), ("gross", 0.0)):
            if name == "gross" and cm == float(c["cost_mult"]):
                res["gross"] = res["net"]
                continue
            res[name] = portfolio.replay(
                t["tk"].to_numpy(np.int64), t["leg"].to_numpy(np.int64), t["ep"].to_numpy(np.int64),
                t["fill"].to_numpy(float), t["st0"].to_numpy(float), t["xp"].to_numpy(np.int64),
                t["xpx"].to_numpy(float), t["rsn"].to_numpy(np.int64), t["camp"].to_numpy(np.int64), paths, p.C,
                ctx.t0, c["leg_risk"] / 100.0, c["camp_risk"] / 100.0, c["port_risk"] / 100.0, c["daily_risk"] / 100.0,
                0.01, cm, n_camp, self.no_cash)
        self.timings["replay"] = self.timings.get("replay", 0.0) + time.time() - _tr
        self.last_replay = res
        eq, heat, inv_, nop, acc, shares, epx, xnet, pnl, rsk, skip_caps, skip_cash, status = res["net"]
        self.last_candidates = t.assign(status=status)
        tr = t[acc].copy()
        tr["shares"], tr["epx"], tr["xnet"], tr["pnl"], tr["risk"] = (shares[acc], epx[acc], xnet[acc], pnl[acc],
                                                                       rsk[acc])
        tr["r_mult"] = tr["pnl"] / tr["risk"]
        tr["notional"] = tr["shares"] * tr["epx"]
        tr["ret_pct"] = tr["pnl"] / tr["notional"] * 100.0
        tr["hold"] = tr["xp"] - tr["ep"]
        tr["reason"] = tr["rsn"]
        # execution diagnostics: stop slippage (fill vs stop in force), gap fills, entry slippage
        stop_in = np.array([paths[k, l, x - 1] if x - 1 >= e else s0 for k, l, e, x, s0 in
                            zip(tr["tk"], tr["leg"], tr["ep"], tr["xp"], tr["st0"])])
        isstop = tr["rsn"].isin([1, 2]).to_numpy()
        risk_per_sh = (tr["fill"] - tr["st0"]).to_numpy()
        tr["stop_slip_r"] = np.where(isstop, (stop_in - tr["xpx"].to_numpy()) / risk_per_sh, np.nan)
        below = isstop & (tr["xpx"].to_numpy() < stop_in - 1e-12)
        tr["fills_below_stop"] = below
        tr["gap"] = below & (tr["rsn"].to_numpy() == 1)  # true intraday gap fill: open already below the stop
        trig = (p.H[tr["tk"], tr["sb"].clip(lower=0)] +
                c["offset"] * (p.H[tr["tk"], tr["sb"].clip(lower=0)] - p.L[tr["tk"], tr["sb"].clip(lower=0)]))
        tr["entry_slip_bps"] = np.where((tr["leg"] == 0) & (c["fill"] == "stop"), (tr["fill"] / trig - 1) * 1e4, np.nan)
        dates = p.dates
        bench = ctx.bench_equity()
        wins = self._windows_d(ctx)
        metrics = {"kind": "portfolio", "signals": {"breakout_events": s["n_events"], "candidate_trades": int(len(t)),
                                                      "accepted_legs": int(len(tr)), "skipped_caps": int(skip_caps),
                                                      "skipped_cash": int(skip_cash)},
                   "risk_definitions": ("leg risk = shares*(entry incl costs - initial stop); open risk = sum "
                                        "shares*max(entry - stop in force, 0); campaign cap counts allocated leg "
                                        "budgets; no leverage"),
                   "cost_model": {"id": COST_MODEL_ID, "multiplier_net": c["cost_mult"],
                                  "scope": "multiplier scales commission, half-spread, entry and stop slippage"},
                   "label": LABEL, "windows": {}}
        eq_g, heat_g, inv_g, nop_g = res["gross"][:4]
        for wn, (a, b) in wins.items():
            ai, bi = max(dates.searchsorted(a), ctx.t0), min(dates.searchsorted(b, side="right") - 1, T - 1)
            sub = tr[(tr["ep"] >= ai) & (tr["ep"] <= bi)]
            metrics["windows"][wn] = {
                "net": mt.portfolio_metrics(eq, dates, ai, bi, sub, bench, heat, inv_, nop),
                "gross_cagr_total": _gross_summary(eq_g, dates, ai, bi),
            }
        metrics["primary"] = "net expectancy_r (trades); CAGR / max drawdown (net) (portfolio)"
        return metrics, tr


def _gross_summary(eq, dates, a, b):
    w = mt.equity_window(eq, a, b)
    if len(w) < 21 or np.isnan(w).any():
        return None
    yrs = (len(w) - 1) / 252.0
    mdd, _ = mt._dd(w)
    return {"cagr": float((w[-1] / w[0]) ** (1 / yrs) - 1), "total_return": float(w[-1] / w[0] - 1), "max_drawdown": mdd}


def save_run(res: dict, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    d = out_dir / f"{res['manifest']['run_no']:04d}-{res['manifest']['run_id']}"
    d.mkdir()
    (d / "manifest.json").write_text(json.dumps(_jsonable(res["manifest"]), indent=1, sort_keys=True))
    (d / "metrics.json").write_text(json.dumps(res["metrics"], indent=1, sort_keys=True))
    if res["trades"] is not None:
        res["trades"].to_parquet(d / "trades.parquet")
    return d
