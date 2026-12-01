"""Part A (pr-0.4 §2): descriptive loss attribution of the #9 reference run. No hypotheses.
Every table reports trade counts; cells with < 30 trades/months say `insufficient sample`, never zero."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .. import portfolio as pf
from ..metrics import INSUFFICIENT, MIN_EVENTS

REASONS = {1: "stop (intraday)", 2: "close below stop (next open)", 3: "SMA50 breach", 4: "Donchian", 5: "end of data"}


def _flag(n: int):
    return INSUFFICIENT if n < MIN_EVENTS else None


def cost_split(tr: pd.DataFrame, cm: float = 1.0) -> dict:
    """Exact decomposition gross P&L - net P&L from logged per-trade fields (cost model cm-0.1):
    commission (both sides), half-spread (both sides), entry slippage, stop slippage (stop exits)."""
    sh, fill, xpx = tr["shares"].to_numpy(), tr["fill"].to_numpy(), tr["xpx"].to_numpy()
    xnet, epx = tr["xnet"].to_numpy(), tr["epx"].to_numpy()
    isstop = tr["rsn"].isin([1, 2]).to_numpy()
    comm = cm * pf.COMMISSION * sh * (epx + xnet)
    spread = cm * pf.HALF_SPREAD * sh * (fill + xpx)
    eslip = cm * pf.ENTRY_SLIP * sh * fill
    sslip = cm * pf.STOP_SLIP * sh * xpx * isstop
    gross = sh * (xpx - fill)
    net = tr["pnl"].to_numpy()
    resid = gross - (comm + spread + eslip + sslip) - net
    return {"gross_pnl": float(gross.sum()), "net_pnl": float(net.sum()), "commission": float(comm.sum()),
            "half_spread": float(spread.sum()), "entry_slippage": float(eslip.sum()), "stop_slippage": float(sslip.sum()),
            "total_costs": float((comm + spread + eslip + sslip).sum()), "max_abs_residual": float(np.abs(resid).max()),
            "n_trades": int(len(tr))}


def funnel(ctx, cfg: dict, metrics: dict) -> pd.DataFrame:
    """A1: stage counts (month-end cells in the development period) and trade counts. P&L only exists for filled trades."""
    first, last = ctx.first_dec, ctx.last_dec
    sl = slice(first, last + 1)
    n, w = cfg["base_n"], cfg["base_width"]
    elig = ctx.elig_m(cfg["hist_years"])[:, sl]
    p1 = ctx.p1(n, cfg)[:, sl]
    _bh, _bl, wok = ctx.base(n, w)
    p2 = wok[:, sl]
    ev = ctx.b_events(cfg)
    ev_dev = int(np.sum((ev[1] >= first) & (ev[1] <= last)))
    s = metrics["signals"]
    rows = [("instrument-months in development period (U0 with a month-end bar)", int(np.isfinite(ctx.mo.C[:, sl]).sum())),
            ("... eligible point-in-time (history, ADV, close > SMA200)", int(elig.sum())),
            ("... and Phase 1 proxy passed", int((elig & p1).sum())),
            ("... and Phase 2 base proxy passed", int((elig & p1 & p2).sum())),
            ("Phase 3 breakout events (Monthly, all stages 1-3 passed)", ev_dev),
            ("events with an entry candidate (daily checklist M-007/M-008 + 20-day breakout + stop-order fill within expiry)", int(s["candidate_trades"])),
            ("accepted by portfolio risk/cash rules (filled legs)", int(s["accepted_legs"])),
            ("skipped by risk caps", int(s["skipped_caps"])), ("skipped by cash", int(s["skipped_cash"]))]
    return pd.DataFrame(rows, columns=["stage", "count"])


def exit_table(tr: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for code, name in REASONS.items():
        s = tr[tr["rsn"] == code]
        rows.append({"exit_type": name, "trades": int(len(s)), "net_pnl": float(s["pnl"].sum()),
                     "expectancy_r": float(s["r_mult"].mean()) if len(s) >= MIN_EVENTS else _flag(len(s)),
                     "win_rate": float((s["pnl"] > 0).mean()) if len(s) >= MIN_EVENTS else _flag(len(s)),
                     "median_hold_days": float(s["hold"].median()) if len(s) >= MIN_EVENTS else _flag(len(s))})
    s = tr
    rows.append({"exit_type": "all", "trades": int(len(s)), "net_pnl": float(s["pnl"].sum()), "expectancy_r": float(s["r_mult"].mean()),
                 "win_rate": float((s["pnl"] > 0).mean()), "median_hold_days": float(s["hold"].median())})
    return pd.DataFrame(rows)


def year_table(ctx, tr: pd.DataFrame, eq: np.ndarray) -> pd.DataFrame:
    dates = ctx.p.dates
    yrs = dates.year
    bench = ctx.bench_equity()
    out = []
    for y in range(2000, 2018):
        idx = np.flatnonzero(yrs == y)
        a, b = idx[0], idx[-1]
        prev = eq[a - 1] if a > 0 else np.nan
        row = {"year": y, "strategy_net_return": float(eq[b] / (prev if np.isfinite(prev) else pf.EQUITY0) - 1)}
        for nm, e in bench.items():
            row[nm + "_return"] = float(e[b] / (e[a - 1] if a > 0 else e[a]) - 1)
        s = tr[tr["ep"].between(a, b)]
        row.update(trades_entered=int(len(s)), net_pnl_entered=float(s["pnl"].sum()),
                   expectancy_r=float(s["r_mult"].mean()) if len(s) >= MIN_EVENTS else _flag(len(s)),
                   win_rate=float((s["pnl"] > 0).mean()) if len(s) >= MIN_EVENTS else _flag(len(s)))
        out.append(row)
    return pd.DataFrame(out)


def regime_table(ctx, tr: pd.DataFrame) -> pd.DataFrame:
    bull = ctx.regime("wk200", 50)[tr["ep"].to_numpy()]
    rows = []
    for name, m in (("bull (S&P 500 close > weekly SMA200), diagnostic", bull), ("not bull, diagnostic", ~bull)):
        s = tr[m]
        rows.append({"regime_at_entry": name, "trades": int(len(s)), "net_pnl": float(s["pnl"].sum()),
                     "expectancy_r": float(s["r_mult"].mean()) if len(s) >= MIN_EVENTS else _flag(len(s)),
                     "win_rate": float((s["pnl"] > 0).mean()) if len(s) >= MIN_EVENTS else _flag(len(s)),
                     "median_trade_return_pct": float(s["ret_pct"].median()) if len(s) >= MIN_EVENTS else _flag(len(s))})
    return pd.DataFrame(rows)


def concentration(tr: pd.DataFrame, tickers: list[str]) -> dict:
    tot = float(tr["pnl"].sum())
    by = tr.groupby("tk")["pnl"].sum().sort_values(ascending=False)
    k10 = max(1, int(np.ceil(0.1 * len(tr))))
    top_tr = tr["pnl"].sort_values(ascending=False).head(k10)
    def share(x):
        return float(x / tot) if tot > 0 else None
    def rest_exp(k):
        rest = tr[~tr["tk"].isin(by.head(k).index)]
        return float(rest["r_mult"].mean()) if len(rest) >= MIN_EVENTS else INSUFFICIENT
    top5 = share(by.head(5).sum())
    return {"net_pnl": tot, "top1_instrument": tickers[int(by.index[0])], "top1_share": share(by.iloc[0]),
            "top5_instruments": [tickers[int(i)] for i in by.head(5).index], "top5_share": top5,
            "top10pct_trades_n": k10, "top10pct_trades_share": share(top_tr.sum()),
            "flag_concentrated": bool(top5 is not None and top5 > 0.5),
            "expectancy_r_without_top1": rest_exp(1), "expectancy_r_without_top5": rest_exp(5),
            "instruments_traded": int(tr["tk"].nunique())}


def mfe_table(tr: pd.DataFrame) -> pd.DataFrame:
    """A5: MFE vs realised. MFE in R (gross, price based) and in % of the fill; realised in R (net) and %.
    'given back' = 1 - sum(realised R) / sum(MFE R), a descriptive ratio with no threshold."""
    risk_ps = (tr["fill"] - tr["st0"]).to_numpy()
    mfe_pct = tr["mfe_r"].to_numpy() * risk_ps / tr["fill"].to_numpy() * 100.0
    rows = []
    for name, m in (("all trades", np.ones(len(tr), bool)), ("winners (net P&L > 0)", (tr["pnl"] > 0).to_numpy()),
                    ("losers (net P&L <= 0)", (tr["pnl"] <= 0).to_numpy())):
        n = int(m.sum())
        if n < MIN_EVENTS:
            rows.append({"group": name, "trades": n, "note": INSUFFICIENT})
            continue
        mr, rr = tr["mfe_r"].to_numpy()[m], tr["r_mult"].to_numpy()[m]
        rows.append({"group": name, "trades": n, "mean_mfe_r": float(mr.mean()), "mean_realised_r": float(rr.mean()),
                     "median_mfe_r": float(np.median(mr)), "median_realised_r": float(np.median(rr)),
                     "mean_mfe_pct": float(mfe_pct[m].mean()), "mean_realised_pct": float(tr["ret_pct"].to_numpy()[m].mean()),
                     "share_of_mfe_given_back": float(1 - rr.sum() / mr.sum()) if mr.sum() > 0 else None})
    return pd.DataFrame(rows)


def worst_months(ctx, inp, eq: np.ndarray) -> dict:
    """§2a: worst 10 % / 20 % of S&P 500 TR monthly returns in 2000-2017 (216 months). Descriptive only."""
    mo = ctx.mo
    j = np.arange(ctx.first_dec, ctx.last_dec + 1)
    rm = inp.rm
    n = len(j)
    # reference strategy monthly return from daily net equity
    pos = mo.end_pos
    def eq_at(p):
        return eq[p] if np.isfinite(eq[p]) else np.nan
    R = np.full(mo.C.shape, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        R[:, 1:] = mo.C[:, 1:] / mo.C[:, :-1] - 1.0
    rows = []
    for jj in j:
        prev = jj - 1
        base = eq_at(pos[prev]) if np.isfinite(eq_at(pos[prev])) else pf.EQUITY0
        r = R[:, jj]
        fin = np.isfinite(r)
        sc = inp.scored[:, prev] & fin
        row = {"month": str(mo.end_dates[jj].date())[:7], "index_return": float(rm[jj]),
               "ew_u0_return": float(r[fin].mean()) if fin.any() else None,
               "median_stock_return": float(np.median(r[fin])) if fin.any() else None,
               "share_scored_negative": float((r[sc] < 0).mean()) if sc.sum() >= 1 else None, "n_scored": int(sc.sum()),
               "reference_strategy_return": float(eq_at(pos[jj]) / base - 1)}
        for h, sel in inp.sets.items():
            s = sel[:, prev] & fin
            row[f"ew_selected_{h}"] = float(r[s].mean()) if s.sum() >= 1 else None
        rows.append(row)
    df = pd.DataFrame(rows)
    out = {}
    for name, frac in (("worst_10pct", 0.10), ("worst_20pct", 0.20)):
        k = int(round(frac * n))
        w = df.sort_values("index_return").head(k).sort_values("month")
        out[name] = {"months": k, "insufficient_sample": bool(k < MIN_EVENTS), "flag": INSUFFICIENT if k < MIN_EVENTS else None, "table": w}
    out["all_months"] = df
    return out


def tie_out(metrics: dict, conc: dict, cost: dict, n_trades: int) -> pd.DataFrame:
    w = metrics["windows"]["dev"]
    ref = [("trades", 586, n_trades), ("net CAGR %", 2.00, round(100 * w["net"]["cagr"], 2)),
           ("gross CAGR % (zero-cost replay of the same trades)", 3.41, round(100 * w["gross_cagr_total"]["cagr"], 2)),
           ("top-5 share of net P&L %", 84.5, round(100 * conc["top5_share"], 1))]
    return pd.DataFrame([{"item": a, "#9 report": b, "this run": c, "match": bool(b == c)} for a, b, c in ref])
