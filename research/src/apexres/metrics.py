"""Metrics (protocol §5.2, §4.4). Cells with < 30 events/trades report `insufficient sample`."""
from __future__ import annotations

import numpy as np
import pandas as pd

MIN_EVENTS = 30
INSUFFICIENT = "insufficient sample"


def _dd(eq: np.ndarray) -> tuple[float, int]:
    peak = np.maximum.accumulate(eq)
    dd = eq / peak - 1.0
    mdd = float(dd.min())
    under = dd < 0
    best = cur = 0
    for u in under:
        cur = cur + 1 if u else 0
        best = max(best, cur)
    return mdd, best


def equity_window(eq: np.ndarray, a: int, b: int):
    """Equity slice with the level at a-1 as base (so returns in window a..b are complete)."""
    base = eq[a - 1] if a > 0 and not np.isnan(eq[a - 1]) else eq[a]
    return np.r_[base, eq[a: b + 1]]


def portfolio_metrics(eq, dates, a, b, trades: pd.DataFrame, bench: dict, heat=None, inv=None, nopen=None,
                      rf: float = 0.0) -> dict:
    """Metrics over daily positions a..b. `trades`: accepted trades with columns entry_pos, pnl, risk,
    r_mult, ret_pct, hold, mae_r, mfe_r, leg, notional, reason."""
    w = equity_window(eq, a, b)
    n = len(w) - 1
    if n < 20 or np.isnan(w).any():
        return {"insufficient_sample": True, "reason": "window too short or equity unknown"}
    yrs = n / 252.0
    r = w[1:] / w[:-1] - 1.0
    tot = w[-1] / w[0] - 1.0
    cagr = (w[-1] / w[0]) ** (1 / yrs) - 1.0
    vol = float(r.std(ddof=1) * np.sqrt(252))
    dn = r[r < 0]
    sortino = float((r.mean() * 252 - rf) / (np.sqrt((np.minimum(r, 0) ** 2).mean()) * np.sqrt(252))) if len(dn) else None
    sharpe = float((r.mean() * 252 - rf) / vol) if vol > 0 else None
    mdd, ddur = _dd(w)
    mdates = dates[a: b + 1].to_period("M")
    s = pd.Series(r, index=mdates)
    worst_month = float(s.groupby(level=0).apply(lambda x: (1 + x).prod() - 1).min())
    out = {"events": int(len(trades)), "years": round(yrs, 3), "total_return": float(tot), "cagr": float(cagr),
           "volatility": vol, "sharpe": sharpe, "sortino": sortino, "rf_annual": rf, "annualisation": 252,
           "max_drawdown": mdd, "max_dd_duration_days": ddur, "worst_month": worst_month,
           "cagr_over_maxdd": float(cagr / abs(mdd)) if mdd < 0 else None}
    if heat is not None:
        out.update(heat_mean=float(np.nanmean(heat[a: b + 1])), heat_max=float(np.nanmax(heat[a: b + 1])),
                   exposure_capital_mean=float(np.nanmean(inv[a: b + 1])),
                   exposure_time_pct=float(np.mean(nopen[a: b + 1] > 0)),
                   concurrent_mean=float(np.nanmean(nopen[a: b + 1])), concurrent_max=int(np.nanmax(nopen[a: b + 1])))
    if len(trades) >= MIN_EVENTS:
        pnl = trades["pnl"].to_numpy()
        win = pnl > 0
        gp, gl = pnl[win].sum(), -pnl[~win].sum()
        rm = trades["r_mult"].to_numpy()
        out.update(
            n_trades=int(len(trades)), n_instruments=int(trades["tk"].nunique()),
            expectancy_r=float(rm.mean()), expectancy_pct=float(trades["ret_pct"].mean()),
            profit_factor=float(gp / gl) if gl > 0 else None, win_rate=float(win.mean()),
            avg_win_pct=float(trades.loc[win, "ret_pct"].mean()) if win.any() else None,
            avg_loss_pct=float(trades.loc[~win, "ret_pct"].mean()) if (~win).any() else None,
            hold_days_median=float(trades["hold"].median()), hold_days_mean=float(trades["hold"].mean()),
            mae_r_mean=float(trades["mae_r"].mean()), mfe_r_mean=float(trades["mfe_r"].mean()),
            gap_fills=int(trades["gap"].sum()) if "gap" in trades else None,
            fills_below_stop_level=int(trades["fills_below_stop"].sum()) if "fills_below_stop" in trades else None,
            entry_slippage_bps_mean=float(trades["entry_slip_bps"].mean()) if "entry_slip_bps" in trades else None,
            stop_slippage_r_mean=float(trades["stop_slip_r"].mean()) if "stop_slip_r" in trades else None,
            turnover_per_year=float(trades["notional"].sum() / w.mean() / yrs),
            leg0_pnl=float(trades.loc[trades["leg"] == 0, "pnl"].sum()),
            addon_pnl=float(trades.loc[trades["leg"] == 1, "pnl"].sum()),
            ex_top1_expectancy_r=_ex_top(trades, 1), ex_top5_expectancy_r=_ex_top(trades, 5),
            top5_instrument_pnl_share=_top_share(trades, 5), top10pct_trade_pnl_share=_top_trade_share(trades))
    else:
        out["n_trades"] = int(len(trades))
        out["trade_metrics"] = INSUFFICIENT
    for name, beq in bench.items():
        bw = equity_window(beq, a, b)
        if np.isnan(bw).any() or len(bw) != len(w):
            out[f"vs_{name}"] = "unknown"
            continue
        br = bw[1:] / bw[:-1] - 1.0
        bcagr = (bw[-1] / bw[0]) ** (1 / yrs) - 1.0
        beta = float(np.cov(r, br)[0, 1] / br.var(ddof=1)) if br.var() > 0 else None
        out[f"vs_{name}"] = {"bench_cagr": float(bcagr), "excess_cagr": float(cagr - bcagr), "beta": beta,
                            "corr": float(np.corrcoef(r, br)[0, 1]), "bench_max_dd": _dd(bw)[0],
                            "relative_max_dd": float(mdd - _dd(bw)[0])}
    return out


def _ex_top(trades, k):
    """Trade-level expectancy (R) with the k instruments of highest total P&L removed (not a re-simulation)."""
    by = trades.groupby("tk")["pnl"].sum().sort_values(ascending=False)
    rest = trades[~trades["tk"].isin(by.head(k).index)]
    return float(rest["r_mult"].mean()) if len(rest) >= MIN_EVENTS else INSUFFICIENT


def _top_share(trades, k):
    tot = trades["pnl"].sum()
    if tot <= 0:
        return None
    by = trades.groupby("tk")["pnl"].sum().sort_values(ascending=False)
    return float(by.head(k).sum() / tot)


def _top_trade_share(trades):
    tot = trades["pnl"].sum()
    if tot <= 0:
        return None
    k = max(1, int(np.ceil(0.1 * len(trades))))
    return float(trades["pnl"].sort_values(ascending=False).head(k).sum() / tot)


def boot_ci_median(values: np.ndarray, groups: np.ndarray, seed: int, B: int = 300):
    """95 % bootstrap interval of the median, resampling instruments (groups) with all their events."""
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(groups, return_inverse=True)
    parts = [values[inv == g] for g in range(len(ug))]
    meds = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, len(parts), len(parts))
        meds[b] = np.median(np.concatenate([parts[i] for i in pick]))
    return float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5))


def event_cell(df: pd.DataFrame, horizon_cols: dict, primary: str, seed: int) -> dict:
    """df: one row per event with ret_/exc_/mfe_/mae_ columns and `tk`. Metrics per cell; <30 -> insufficient."""
    n = len(df)
    out = {"events": n, "instruments": int(df["tk"].nunique()) if n else 0}
    if n < MIN_EVENTS:
        out["status"] = INSUFFICIENT
        return out
    for name, col in horizon_cols.items():
        v = df[col].to_numpy(float)
        ok = ~np.isnan(v)
        out[f"{name}_n"] = int(ok.sum())
        out[f"{name}_median"] = float(np.median(v[ok])) if ok.any() else None
    pv = df[primary].to_numpy(float)
    ok = ~np.isnan(pv)
    out["primary"] = primary
    out["primary_n"] = int(ok.sum())
    if ok.sum() >= MIN_EVENTS:
        out["primary_median"] = float(np.median(pv[ok]))
        out["primary_mean"] = float(pv[ok].mean())
        out["hit_rate"] = float((pv[ok] > 0).mean())
        out["primary_ci95"] = boot_ci_median(pv[ok], df["tk"].to_numpy()[ok], seed)
    else:
        out["status"] = INSUFFICIENT
    for c in df.columns:
        if c.startswith(("mfe_", "mae_", "fail_")):
            v = df[c].to_numpy(float)
            out[f"{c}_mean"] = float(np.nanmean(v)) if np.isfinite(v).any() else None
    return out
