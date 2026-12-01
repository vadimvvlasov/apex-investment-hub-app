"""Descriptive tables E1-E6 and S1-S4 (pr-0.5 §2). No hypothesis, no p-values, not in the multiple-testing count.
Cells with < 30 trades report `insufficient sample`, never zero."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..metrics import INSUFFICIENT, MIN_EVENTS
from .runs import s4  # noqa: F401

REASONS = {1: "stop (intraday)", 2: "close below stop (next open)", 3: "SMA50 breach", 4: "Donchian", 5: "end of data"}
HOLD_BINS = [(0, 10, "<= 10"), (11, 20, "11-20"), (21, 40, "21-40"), (41, 80, "41-80"), (81, 160, "81-160"), (161, 10**9, "> 160")]
MFE_BINS = [(0, 1, "0-1"), (1, 2, "1-2"), (2, 4, "2-4"), (4, 8, "4-8"), (8, np.inf, "> 8")]


def _giveback(mfe_r: np.ndarray, r: np.ndarray):
    return float(1.0 - r.sum() / mfe_r.sum()) if mfe_r.sum() > 0 else None


def _risk_ps(tr):
    return (tr["fill"] - tr["st0"]).to_numpy()


def e1(tr: pd.DataFrame) -> pd.DataFrame:
    rows = []
    groups = [(REASONS[c], tr["rsn"] == c) for c in REASONS] + [("all trades", pd.Series(True, index=tr.index))]
    for name, m in groups:
        s = tr[m.to_numpy()]
        n = len(s)
        if n == 0:
            continue
        row = {"exit_type": name, "trades": n}
        if n < MIN_EVENTS:
            row["note"] = INSUFFICIENT
            rows.append(row)
            continue
        rp = _risk_ps(s)
        row.update(mean_mfe_r=float(s["mfe_r"].mean()), mean_mae_r=float(s["mae_r"].mean()),
                   mean_mfe_pct=float((s["mfe_r"] * rp / s["fill"]).mean() * 100), mean_mae_pct=float((s["mae_r"] * rp / s["fill"]).mean() * 100),
                   mean_realised_r=float(s["r_mult"].mean()), median_realised_r=float(s["r_mult"].median()),
                   share_of_mfe_given_back=_giveback(s["mfe_r"].to_numpy(), s["r_mult"].to_numpy()))
        rows.append(row)
    return pd.DataFrame(rows)


def e2(tr: pd.DataFrame) -> pd.DataFrame:
    d = (tr["fill"] - tr["st0"]) / tr["fill"] * 100.0
    q = pd.qcut(d, 4, labels=False, duplicates="drop")
    edges = d.quantile([0, .25, .5, .75, 1.0]).to_numpy()
    rows = []
    for i in sorted(q.unique()):
        s = tr[q == i]
        ds = d[q == i]
        n = len(s)
        row = {"stop_distance_quartile": f"Q{i + 1}", "range_pct_of_fill": f"{edges[i]:.2f}-{edges[i + 1]:.2f}", "trades": n}
        if n < MIN_EVENTS:
            row["note"] = INSUFFICIENT
        else:
            st = s["rsn"].isin([1, 2])
            los = s[s["pnl"] <= 0]
            row.update(median_stop_distance_pct=float(ds.median()), mean_realised_r=float(s["r_mult"].mean()),
                       mean_r_of_losers=float(los["r_mult"].mean()) if len(los) else None, n_losers=int(len(los)),
                       share_exits_fill_below_stop=float(s.loc[st, "fills_below_stop"].mean()) if st.any() else None,
                       mean_stop_slippage_r=float(s["stop_slip_r"].mean()))
        rows.append(row)
    return pd.DataFrame(rows)


def e3(tr: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for lo, hi, name in HOLD_BINS:
        s = tr[(tr["hold"] >= lo) & (tr["hold"] <= hi)]
        n = len(s)
        row = {"holding_days": name, "trades": n}
        if n < MIN_EVENTS:
            row["note"] = INSUFFICIENT
            if n:
                row["net_pnl"] = float(s["pnl"].sum())  # P&L is a sum, shown; expectancy suppressed
        else:
            row.update(net_pnl=float(s["pnl"].sum()), expectancy_r=float(s["r_mult"].mean()))
        rows.append(row)
    return pd.DataFrame(rows)


def e4(tr: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for lo, hi, name in MFE_BINS:
        s = tr[(tr["mfe_r"] >= lo) & (tr["mfe_r"] < hi)]
        n = len(s)
        row = {"mfe_r_bin": name, "trades": n}
        if n < MIN_EVENTS:
            row["note"] = INSUFFICIENT
        else:
            row.update(mean_mfe_r=float(s["mfe_r"].mean()), mean_realised_r=float(s["r_mult"].mean()),
                       share_of_mfe_given_back=_giveback(s["mfe_r"].to_numpy(), s["r_mult"].to_numpy()))
        rows.append(row)
    return pd.DataFrame(rows)


def _top5(tr):
    tot = tr["pnl"].sum()
    if tot <= 0:
        return None
    return float(tr.groupby("tk")["pnl"].sum().sort_values(ascending=False).head(5).sum() / tot)


def e5(tr: pd.DataFrame, ctx) -> tuple[pd.DataFrame, pd.DataFrame]:
    closed = tr[tr["rsn"] != 5]
    rows = []
    for name, s in (("closed trades only (end-of-data positions excluded)", closed), ("including end-of-data positions marked to last close", tr)):
        rows.append({"set": name, "trades": len(s), "net_pnl": float(s["pnl"].sum()), "expectancy_r": float(s["r_mult"].mean()), "top5_share": _top5(s)})
    eod = tr[tr["rsn"] == 5].sort_values("pnl", ascending=False)
    lst = pd.DataFrame({"ticker": np.array(ctx.p.tickers)[eod["tk"].to_numpy()], "entry_date": ctx.p.dates[eod["ep"].to_numpy()].date,
                        "fill": eod["fill"].to_numpy(), "last_close_marked": eod["xpx"].to_numpy(), "net_pnl": eod["pnl"].to_numpy(),
                        "r_multiple": eod["r_mult"].to_numpy()})
    tot = tr["pnl"].sum()
    lst["share_of_total_net_pnl"] = lst["net_pnl"] / tot
    return pd.DataFrame(rows), lst


def e6(runs_dir, index: pd.DataFrame, ref_no: int = 616) -> pd.DataFrame:
    """All 35 #9 block X runs (stored outputs, not re-executed) side by side. cm-0.1, gross and net."""
    import json
    rows = []
    x = index[index["block"] == "X"].sort_values("run_no")
    for _, r in x.iterrows():
        d = next(runs_dir.glob(f"{int(r['run_no']):04d}-*"))
        m = json.loads((d / "metrics.json").read_text())["windows"]["dev"]
        n, g = m["net"], m["gross_cagr_total"]
        rows.append({"run_no_9": int(r["run_no"]), "configuration": r["label"], "is_reference": int(r["run_no"]) == ref_no,
                     "carries_a_verdict": r["label"] in ("m2/sma2", "m3/donch2", "m4/atr7x4/sma2", "m5/atr7x4/donch2"),
                     "trades": n.get("n_trades"), "net_cagr": n.get("cagr"), "gross_cagr": g["cagr"] if g else None,
                     "net_expectancy_r": n.get("expectancy_r"), "net_max_drawdown": n.get("max_drawdown"),
                     "cagr_over_maxdd": n.get("cagr_over_maxdd"), "output_hash": r["output_hash"][:12]})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- cash-skip side
def s1(c: pd.DataFrame) -> dict[str, pd.DataFrame]:
    sk = c[c["status"] == 2]
    by_year = c.groupby("year").agg(candidates=("tk", "size"), filled=("status", lambda s: int((s == 1).sum())),
                                    skipped_cash=("status", lambda s: int((s == 2).sum()))).reset_index()
    pos_bins = [(0, 4, "0-4"), (5, 9, "5-9"), (10, 14, "10-14"), (15, 10**9, ">= 15")]
    cap_bins = [(0, .25, "0-25 %"), (.25, .5, "25-50 %"), (.5, .75, "50-75 %"), (.75, 10, "75-100 %")]
    pr = [{"open_positions_at_prior_close": nm, "candidates": int(((c["open_positions_prev_close"] >= lo) & (c["open_positions_prev_close"] <= hi)).sum()),
           "skipped_cash": int(((sk["open_positions_prev_close"] >= lo) & (sk["open_positions_prev_close"] <= hi)).sum())} for lo, hi, nm in pos_bins]
    cb = [{"capital_invested_at_prior_close": nm, "candidates": int(((c["capital_invested_prev_close"] >= lo) & (c["capital_invested_prev_close"] < hi)).sum()),
           "skipped_cash": int(((sk["capital_invested_prev_close"] >= lo) & (sk["capital_invested_prev_close"] < hi)).sum())} for lo, hi, nm in cap_bins]
    return {"by_year": by_year, "by_open_positions": pd.DataFrame(pr), "by_capital_invested": pd.DataFrame(cb)}


def s2(c: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for name, m in (("skipped for cash", c["status"] == 2), ("filled", c["status"] == 1)):
        s = c[m]
        rows.append({"group": name, "candidates": len(s), "median_stop_distance_pct_of_trigger": float(s["stop_pct_trigger"].median()),
                     "median_C1": float(s["C1"].median()), "median_C5": float(s["C5"].median()),
                     "unknown_C1_C5_count": int(s["C1"].isna().sum()), "unknown_C1_C5_share": float(s["C1"].isna().mean())})
    return pd.DataFrame(rows)


def s3(c: pd.DataFrame) -> pd.DataFrame:
    """COUNTERFACTUAL, NOT REALISED. Never summed into a P&L claim. Censored = not exited by 2017-12-29 (marked to last close)."""
    rows = []
    for name, m in (("skipped for cash (counterfactual, not realised)", c["status"] == 2), ("skipped by risk caps (counterfactual, not realised)", c["status"].isin([3, 5])),
                    ("filled candidates (realised R is in the trade log; same pre-cost definition)", c["status"] == 1)):
        s = c[m]
        n = len(s)
        row = {"group": name, "candidates": n, "censored": int(s["censored"].sum())}
        if n < MIN_EVENTS:
            row["note"] = INSUFFICIENT
        else:
            for lab, sub in (("all", s), ("excluding censored", s[~s["censored"]])):
                row[f"mean_r_pre_cost ({lab})"] = float(sub["r_pre_cost"].mean())
                row[f"median_r_pre_cost ({lab})"] = float(sub["r_pre_cost"].median())
                row[f"mean_r_net_cm0.1 ({lab})"] = float(sub["r_net"].mean())
                row[f"share_r_net_positive ({lab})"] = float((sub["r_net"] > 0).mean())
        rows.append(row)
    return pd.DataFrame(rows)
