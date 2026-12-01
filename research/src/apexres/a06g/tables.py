"""Descriptive tables D1-D8 (pr-0.6 §2). No hypothesis, no p-values, not in the multiple-testing count.
Count cells are counts (facts); rate / ratio cells with < 30 trades show `insufficient sample`, never zero."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from ..metrics import INSUFFICIENT, MIN_EVENTS, equity_window
from . import hyp

CAP_BINS = [(0, .25, "0-25 %"), (.25, .5, "25-50 %"), (.5, .75, "50-75 %"), (.75, 10, "75-100 %")]


def month_end_idx(dates: pd.DatetimeIndex, a: int, b: int) -> np.ndarray:
    """Position of the last trading day of every calendar month inside a..b."""
    per = pd.Series(np.arange(a, b + 1), index=dates[a:b + 1].to_period("M"))
    return per.groupby(level=0).last().to_numpy()


def d1(runs: dict, dates: pd.DatetimeIndex, a: int, b: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    """runs: label -> {inv, nopen}. Month-end exposure, time-weighted idle capital, share of months > 75 % invested."""
    me = month_end_idx(dates, a, b)
    summ, byyear = [], []
    for lab, r in runs.items():
        inv, nop = r["inv"], r["nopen"]
        m_inv, m_nop = inv[me], nop[me]
        mean_inv = float(np.nanmean(inv[a:b + 1]))
        summ.append({"run": lab, "month_end_mean_share_invested": float(m_inv.mean()), "month_end_mean_open_positions": float(m_nop.mean()),
                     "time_weighted_mean_share_invested": mean_inv, "time_weighted_idle_capital": 1.0 - mean_inv,
                     "share_of_months_over_75pct_invested": float((m_inv > 0.75).mean()), "months": int(len(me)),
                     "invested_exceeds_100pct": bool(np.nanmax(inv[a:b + 1]) > 1.0 + 1e-9)})
        yrs = dates[me].year
        for y in sorted(set(yrs)):
            k = yrs == y
            byyear.append({"run": lab, "year": int(y), "month_end_mean_share_invested": float(m_inv[k].mean()),
                           "month_end_mean_open_positions": float(m_nop[k].mean()), "idle_capital_month_end": float(1.0 - m_inv[k].mean())})
    return pd.DataFrame(summ), pd.DataFrame(byyear)


def d2(runs: dict, bh: dict, a: int, b: int) -> pd.DataFrame:
    """Drawdown vs capital deployed. runs: label -> {eq, inv, nopen}; bh: {label: eq} buy-and-hold curves."""
    rows = []
    for lab, r in runs.items():
        s = hyp.eq_stats(r["eq"], a, b)
        w = equity_window(r["eq"], a, b)
        dd = w / np.maximum.accumulate(w) - 1.0
        tr = int(np.argmin(dd))  # index in w; w[0] is the base before a
        pos = a + tr - 1 if tr > 0 else a
        mean_exp = float(np.nanmean(r["inv"][a:b + 1]))
        rows.append({"run": lab, "net_cagr": s["cagr"], "max_drawdown": s["max_drawdown"], "trough_date": str(r["dates"][pos].date()),
                     "share_invested_at_trough": float(r["inv"][pos]), "open_positions_at_trough": int(r["nopen"][pos]),
                     "time_weighted_mean_exposure": mean_exp, "net_cagr_per_unit_mean_exposure": float(s["cagr"] / mean_exp) if mean_exp > 0 else None})
    for lab, eq in bh.items():
        s = hyp.eq_stats(eq, a, b)
        rows.append({"run": lab, "net_cagr": s["cagr"], "max_drawdown": s["max_drawdown"], "trough_date": "n/a", "share_invested_at_trough": 1.0,
                     "open_positions_at_trough": None, "time_weighted_mean_exposure": 1.0,
                     "net_cagr_per_unit_mean_exposure": s["cagr"]})
    return pd.DataFrame(rows)


def d3(ref: dict, relaxed: dict, bh: dict, sp: dict | None) -> pd.DataFrame:
    rows = [{"step": "0 reference (cash-limited)", "net_cagr": ref["cagr"], "max_drawdown": ref["max_drawdown"], "label": "reference"},
            {"step": "1 relaxed cash (#23 S5, reused by hash)", "net_cagr": relaxed["cagr"], "max_drawdown": relaxed["max_drawdown"],
             "label": "UPPER BOUND, NOT A RULE (cash constraint removed; share invested above 100 %; no leverage claim)"},
            {"step": "2 equal-weight buy-and-hold of U0", "net_cagr": bh["cagr"], "max_drawdown": bh["max_drawdown"],
             "label": "optimistic upper bound (U0 survivorship)"}]
    if sp is not None:
        rows.append({"step": "context: S&P 500 TR buy-and-hold", "net_cagr": sp["cagr"], "max_drawdown": sp["max_drawdown"], "label": "context (benchmark of C1, pr-0.4 §3.1)"})
    else:
        rows.append({"step": "context: S&P 500 TR buy-and-hold", "net_cagr": "unknown", "max_drawdown": "unknown", "label": "unknown (not computable from the snapshot)"})
    df = pd.DataFrame(rows)
    d = [{"step": "difference step 1 minus 0 (cash limits)", "net_cagr": relaxed["cagr"] - ref["cagr"], "max_drawdown": relaxed["max_drawdown"] - ref["max_drawdown"],
          "label": "descriptive, not an additive causal share"},
         {"step": "difference step 2 minus 1 (the strategy's own entries and exits plus universe composition)", "net_cagr": bh["cagr"] - relaxed["cagr"],
          "max_drawdown": bh["max_drawdown"] - relaxed["max_drawdown"], "label": "descriptive, not an additive causal share"}]
    if sp is not None:
        d.append({"step": "difference U0 buy-and-hold minus S&P 500 TR (how much of the buy-and-hold figure belongs to U0 itself)", "net_cagr": bh["cagr"] - sp["cagr"],
                  "max_drawdown": bh["max_drawdown"] - sp["max_drawdown"], "label": "descriptive, context"})
    return pd.concat([df, pd.DataFrame(d)], ignore_index=True)


def d4(curves: dict, dates: pd.DatetimeIndex, a: int, b: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    tot, rows = [], []
    for lab, eq in curves.items():
        s = hyp.eq_stats(eq, a, b)
        tot.append({"series": lab, "cagr": s["cagr"], "max_drawdown": s["max_drawdown"]})
    yrs = dates.year
    for y in range(2000, 2018):
        idx = np.flatnonzero(yrs == y)
        lo, hi = idx[0], idx[-1]
        row = {"year": y}
        for lab, eq in curves.items():
            row[lab + "_return"] = float(eq[hi] / (eq[lo - 1] if lo > 0 else eq[lo]) - 1)
        rows.append(row)
    return pd.DataFrame(tot), pd.DataFrame(rows)


def d5(cands: dict, heat_max: dict) -> pd.DataFrame:
    """Skips and cap binding per run. cands: label -> candidates frame with status and capital_invested_prev_close."""
    rows = []
    for lab, c in cands.items():
        sk = c[c["status"] == 2]
        row = {"run": lab, "candidates": int(len(c)), "fills": int((c["status"] == 1).sum()), "skipped_cash": int(len(sk))}
        for lo, hi, nm in CAP_BINS:
            row[f"skipped_cash_at_{nm.replace(' ', '')}_invested"] = int(((sk["capital_invested_prev_close"] >= lo) & (sk["capital_invested_prev_close"] < hi)).sum())
        row.update(skipped_portfolio_risk_cap=int((c["status"] == 3).sum()), skipped_daily_risk_cap=int((c["status"] == 5).sum()),
                   skipped_other_not_sizable=int((c["status"] == 4).sum()),
                   days_with_a_cap_binding=int(c.loc[c["status"].isin([3, 5]), "ep"].nunique()),
                   max_open_risk_share_of_equity=heat_max[lab])
        rows.append(row)
    return pd.DataFrame(rows)


def d6(trades: dict, tickers: list[str]) -> pd.DataFrame:
    rows = []
    for lab, tr in trades.items():
        tot = float(tr["pnl"].sum())
        eod = tr[tr["rsn"] == 5]
        t1, t5 = hyp.top_share(tr, 1), hyp.top_share(tr, 5)
        by = tr.groupby("tk")["pnl"].sum().sort_values(ascending=False)
        rows.append({"run": lab, "trades": int(len(tr)), "net_pnl": tot, "top1_instrument": tickers[int(by.index[0])] if len(by) else None,
                     "top1_share_of_net_pnl": t1 if t1 is not None else "n/a (net P&L <= 0)",
                     "top5_share_of_net_pnl": t5 if t5 is not None else "n/a (net P&L <= 0)",
                     "concentrated_top5_over_50pct": bool(t5 > 0.5) if t5 is not None else None,
                     "end_of_data_positions": int(len(eod)),
                     "end_of_data_share_of_net_pnl": float(eod["pnl"].sum() / tot) if tot > 0 else "n/a (net P&L <= 0)"})
    return pd.DataFrame(rows)


def d7(runs_dir, index: pd.DataFrame) -> pd.DataFrame:
    """All 90 #9 block R runs (stored outputs, not re-executed)."""
    rows = []
    for _, r in index[index["block"] == "R"].sort_values("run_no").iterrows():
        d = next(runs_dir.glob(f"{int(r['run_no']):04d}-*"))
        m = json.loads((d / "metrics.json").read_text())["windows"]["dev"]
        n, g = m["net"], m["gross_cagr_total"]
        leg, camp, port, day, addon = r["label"].split("/")
        nt = n.get("n_trades")
        rows.append({"run_no_9": int(r["run_no"]), "risk_per_leg_pct": float(leg[3:]), "max_campaign_risk_pct": float(camp[4:]), "max_portfolio_open_risk_pct": float(port[4:]),
                     "daily_new_risk_pct": float(day[3:]), "addon_trigger": addon, "trades": nt,
                     "net_cagr": n.get("cagr"), "gross_cagr": g["cagr"] if g else None, "net_max_drawdown": n.get("max_drawdown"),
                     "cagr_over_maxdd": n.get("cagr_over_maxdd"),
                     "net_expectancy_r": n.get("expectancy_r") if nt is not None and nt >= MIN_EVENTS else INSUFFICIENT,
                     "used_as_arm_or_reference_in_A0.6g": r["label"] in ("leg0.5/camp2.0/port10.0/day4.0/none", "leg1.0/camp2.0/port10.0/day4.0/none", "leg2.0/camp2.0/port10.0/day4.0/none"),
                     "output_hash": r["output_hash"][:12]})
    return pd.DataFrame(rows)


def d8(draws: dict) -> pd.DataFrame:
    """draws: arm -> {metric: list of 100 values}. Mean, p5, p50, p95 of the control distribution."""
    rows = []
    for arm, dm in draws.items():
        for metric, v in dm.items():
            a = np.array([np.nan if x is None else x for x in v], float)
            f = a[np.isfinite(a)]
            rows.append({"arm": arm, "metric": metric, "draws": int(len(a)), "evaluable": int(len(f)), "mean": float(f.mean()) if len(f) else None,
                         "p5": float(np.percentile(f, 5)) if len(f) else None, "p50": float(np.percentile(f, 50)) if len(f) else None,
                         "p95": float(np.percentile(f, 95)) if len(f) else None})
    return pd.DataFrame(rows)
