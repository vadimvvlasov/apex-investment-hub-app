"""Backtest integrity checks (protocol §6.1, `04` §2 Backtest). A mismatch fails the task."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import indicators as ind
from .data import Panel, load_panel
from .runner import Ctx, Engine


def _eq(a, b) -> bool:
    return bool(np.array_equal(np.asarray(a), np.asarray(b), equal_nan=True)) if np.asarray(a).dtype.kind == "f" \
        else bool(np.array_equal(a, b))


def truncation_check(engine: Engine, spec: dict, cut_dates: list[str]) -> dict:
    """Re-run on data truncated at each cut date; decisions at/before the cut must be identical.

    Compared: eligibility, checklist, breakout signal, flag breaks, ATR, SMA50, Donchian low (all positions
    <= cut); Monthly breakout events whose decision date <= cut; entry decisions (ticker, entry bar, fill)
    of first legs with entry bar < cut.

    A Monthly bar counts as known at the cut only if its calendar period ended on/before the cut (a cut on the last
    session of a month that ends on a weekend leaves that bar incomplete, as `resample` requires; first run of this
    check on 2012-06-29 flagged exactly that, a harness comparison artefact, see results report)."""
    c = spec["params"]
    ctx = engine.context(c["mode"])
    sf = engine.signals(ctx, c)
    sim_f = engine._simulate(ctx, c, sf)
    ev_f = ctx.b_events(c)
    names_f = np.array(ctx.p.tickers)
    out = {"cuts": {}, "ok": True}
    for cut in cut_dates:
        pt = load_panel(engine.snapshot_dir, c["mode"], end=pd.Timestamp(cut), check_hash=False)
        ct = Ctx(pt)
        st = engine.signals(ct, c)
        n = len(pt.dates)
        # align tickers (same set expected)
        assert pt.tickers == ctx.p.tickers
        res = {}
        for key in ("elig", "chk", "sig", "flagbrk"):
            res[key] = _eq(sf[key][:, :n], st[key][:, :n])
        res["atr"] = _eq(ctx.atr(c["atr_period"], c["atr_method"])[:, :n], ct.atr(c["atr_period"], c["atr_method"]))
        res["sma50"] = _eq(ctx.sma50()[:, :n], ct.sma50())
        res["dlow"] = _eq(ctx.dlow()[:, :n], ct.dlow())
        res["gate"] = _eq(sf["gate"][:, :n], st["gate"][:, :n])
        ev_t = ct.b_events(c)
        last = ct.p.dates[-1]
        set_f = {(names_f[k], ctx.mo.end_dates[j]) for k, j in zip(ev_f[0], ev_f[1]) if ctx.mo.periods[j].end_time.normalize() <= last}
        set_t = {(names_f[k], ct.mo.end_dates[j]) for k, j in zip(ev_t[0], ev_t[1])}
        res["breakout_events"] = set_f == set_t
        sim_t = engine._simulate(ct, c, st)

        def entries(o, limit):
            leg, ep, fill = o[0], o[1], o[2]
            m = (leg == 0) & (ep >= 0) & (ep < limit)
            kk, _ = np.nonzero(m)
            return sorted(zip(kk.tolist(), ep[m].tolist(), np.round(fill[m], 9).tolist()))
        res["entries"] = entries(sim_f, n - 1) == entries(sim_t, n - 1)
        out["cuts"][cut] = res
        out["ok"] &= all(res.values())
    return out


def same_close_check(engine: Engine, spec: dict) -> dict:
    """Every fill bar is strictly after the decision bar; fill price lies inside the fill bar's range."""
    c = spec["params"]
    ctx = engine.context(c["mode"])
    res = engine.run(spec)
    tr = res["trades"]
    p = ctx.p
    tk, ep, sb, fill = tr["tk"].to_numpy(), tr["ep"].to_numpy(), tr["sb"].to_numpy(), tr["fill"].to_numpy()
    after = bool(np.all(ep > sb))
    inside = bool(np.all((fill >= p.L[tk, ep] - 1e-9) & (fill <= p.H[tk, ep] + 1e-9)))
    not_prev_close = bool(np.all(~((ep == sb + 0) & (fill == p.C[tk, np.maximum(ep - 1, 0)]))))
    return {"trades": int(len(tr)), "entry_bar_after_decision_bar": after, "fill_inside_entry_bar_range": inside,
            "no_same_close_fill": not_prev_close, "ok": after and inside and not_prev_close}


def sma_null_check(p: Panel, n: int = 200) -> dict:
    """SMA(n) must be NaN until n valid observations exist, and NaN whenever its window holds an unknown bar."""
    s = ind.sma(p.C, n)
    valid = ~np.isnan(p.C)
    cnt = np.cumsum(valid, axis=1)
    early = (cnt < n) & ~np.isnan(s)  # value before n valid bars
    # a window with any unknown bar
    win_bad = np.zeros_like(valid)
    nv = np.cumsum(~valid, axis=1)
    sh = np.zeros_like(nv)
    sh[:, n:] = nv[:, :-n]
    win_bad = (nv - sh) > 0
    leaked = win_bad & ~np.isnan(s)
    return {"n": n, "values_before_n_valid_bars": int(early.sum()), "values_with_unknown_in_window": int(leaked.sum()),
            "ok": int(early.sum()) == 0 and int(leaked.sum()) == 0}


def reproducibility(engine: Engine, spec: dict) -> dict:
    a = engine.run(spec)["manifest"]["output_hash"]
    b = engine.run(spec)["manifest"]["output_hash"]
    return {"hash_1": a, "hash_2": b, "ok": a == b}
