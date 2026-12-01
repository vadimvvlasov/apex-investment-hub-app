"""Statistics and verdict rule of pr-0.6 §3.3 (H-G1, H-G2). Pure functions.

O1 = net CAGR / |net max drawdown| (portfolio, development period); O2 = net CAGR.
p = (1 + number of the arm's random-subset draws with a value >= the arm's value) / (number of draws + 1)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .. import metrics as mt
from ..a06c import stats
from . import DAILY_WINDOWS, MIN_N, Q_FDR


def eq_stats(eq: np.ndarray, a: int, b: int) -> dict:
    """CAGR, max drawdown and O1 of the equity curve restricted to positions a..b (same arithmetic as metrics.portfolio_metrics)."""
    w = mt.equity_window(eq, a, b)
    n = len(w) - 1
    if n < 20 or np.isnan(w).any():
        return {"cagr": None, "max_drawdown": None, "o1": None}
    cagr = float((w[-1] / w[0]) ** (252.0 / n) - 1.0)
    mdd, _ = mt._dd(w)
    return {"cagr": cagr, "max_drawdown": float(mdd), "o1": float(cagr / abs(mdd)) if mdd < 0 else None}


def rank_p(value: float | None, draws) -> float | None:
    """One-sided rank p against the control draws (NaN draws count as not >= the value; denominator = draws + 1)."""
    if value is None or not np.isfinite(value):
        return None
    a = np.asarray([np.nan if x is None else x for x in draws], float)
    return float((1 + np.sum(np.isfinite(a) & (a >= value))) / (len(a) + 1))


def adjust(p: dict[str, float], family: int = 4) -> dict:
    """BH / BY over the tests that have a p-value (insufficient-sample tests excluded); Bonferroni uses the registered family size."""
    keys = list(p)
    v = np.array([p[k] for k in keys], float)
    if len(v) == 0:
        return {"keys": [], "raw": [], "BH": [], "BY": [], "Bonferroni": [], "excluded": family}
    return {"keys": keys, "raw": v.tolist(), "BH": stats.bh(v).tolist(), "BY": stats.by(v).tolist(),
            "Bonferroni": np.minimum(1.0, v * family).tolist(), "excluded": family - len(v)}


def window_signs(arm_eq, ref_eq, arm_tr: pd.DataFrame, ref_tr: pd.DataFrame, dates: pd.DatetimeIndex, t0: int, full_sign: float) -> dict:
    rows = []
    for a, b in DAILY_WINDOWS:
        lo, hi = max(dates.searchsorted(pd.Timestamp(a)), t0), dates.searchsorted(pd.Timestamp(b), side="right") - 1
        na = int(((arm_tr["ep"] >= lo) & (arm_tr["ep"] <= hi)).sum())
        nr = int(((ref_tr["ep"] >= lo) & (ref_tr["ep"] <= hi)).sum())
        row = {"window": f"{a[:4]}-{b[:4]}", "trades_arm": na, "trades_ref": nr}
        sa, sr = eq_stats(arm_eq, lo, hi), eq_stats(ref_eq, lo, hi)
        if na < MIN_N or nr < MIN_N or sa["o1"] is None or sr["o1"] is None:
            row["insufficient_sample"] = True
        else:
            d = sa["o1"] - sr["o1"]
            row.update(insufficient_sample=False, O1_arm=sa["o1"], O1_ref=sr["o1"], O1_diff=d, same_sign=bool(np.sign(d) == np.sign(full_sign)))
        rows.append(row)
    ev = [r for r in rows if not r["insufficient_sample"]]
    ok = sum(r["same_sign"] for r in ev)
    return {"windows": rows, "evaluable": len(ev), "same_sign": int(ok), "pass": bool(len(ev) >= 4 and ok >= 4)}


def top_instruments(ref_tr: pd.DataFrame, k: int) -> np.ndarray:
    return ref_tr.groupby("tk")["pnl"].sum().sort_values(ascending=False).head(k).index.to_numpy()


def top_share(tr: pd.DataFrame, k: int = 5):
    tot = tr["pnl"].sum()
    if tot <= 0:
        return None
    return float(tr.groupby("tk")["pnl"].sum().sort_values(ascending=False).head(k).sum() / tot)


def sign_ok(o1_arm, o1_ref, full_sign: float, n_arm: int, n_ref: int) -> dict:
    if n_arm < MIN_N or n_ref < MIN_N or o1_arm is None or o1_ref is None:
        return {"insufficient_sample": True, "trades_arm": n_arm, "trades_ref": n_ref}
    d = o1_arm - o1_ref
    return {"insufficient_sample": False, "O1_arm": o1_arm, "O1_ref": o1_ref, "O1_diff": d, "same_sign": bool(np.sign(d) == np.sign(full_sign)),
            "trades_arm": n_arm, "trades_ref": n_ref}


def verdict(h: str, d: dict, adj: dict) -> dict:
    """Pre-registered rule pr-0.6 §3.3 (a)-(g). `d` holds the evidence for one hypothesis."""
    if d.get("insufficient_sample"):
        return {"label": "insufficient sample"}
    i1 = adj["keys"].index(f"{h}-O1")
    i2 = adj["keys"].index(f"{h}-O2") if f"{h}-O2" in adj["keys"] else None
    bh, by_, bf = adj["BH"][i1], adj["BY"][i1], adj["Bonferroni"][i1]
    higher = bool(d["O1_arm"] > d["O1_ref"])
    a_bh = bool(higher and bh <= Q_FDR)
    a_all = bool(a_bh and by_ <= Q_FDR and bf <= Q_FDR)
    b = bool(d["O2_arm"] is not None and d["O2_ref"] is not None and d["O2_arm"] > d["O2_ref"])
    c = bool(d["windows"]["pass"])
    dd = bool((not d["cost_2x"]["insufficient_sample"]) and d["cost_2x"]["same_sign"])
    e = bool(d["control_e"])
    s = d["sign_checks"]
    f = bool((not s["eod_excluded"]["insufficient_sample"]) and s["eod_excluded"]["same_sign"])
    g = bool(all((not s[k]["insufficient_sample"]) and s[k]["same_sign"] for k in ("without_top1", "without_top5")))
    others = b and c and dd and e and f and g
    opposite = bool(d["O1_arm"] < d["O1_ref"])
    if a_all and others:
        label = "evidence consistent with H"
    elif a_bh and others:
        label = "weak evidence"
    elif opposite:
        label = "not supported (opposite direction)" + ("" if e else "; no evidence beyond the universe's own bias")
    elif not e:
        label = "no evidence beyond the universe's own bias"
    else:
        label = "not supported"
    return {"label": label, "a_O1_higher": higher, "a_BH": a_bh, "a_BH_BY_Bonferroni": a_all, "b_O2_higher": b, "c_windows": c,
            "d_2x_costs_same_sign": dd, "e_control": e, "f_eod_excluded": f, "g_without_top1_top5": g,
            "O1_BH": bh, "O1_BY": by_, "O1_Bonferroni": bf,
            "O2_adjusted": None if i2 is None else {"BH": adj["BH"][i2], "BY": adj["BY"][i2], "Bonferroni": adj["Bonferroni"][i2]},
            "cost_sensitive": not dd, "opposite_direction": opposite}
