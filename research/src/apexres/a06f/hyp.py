"""Statistics and verdict rule of pr-0.5 §3.3 (all seven hypotheses). Pure functions over trade logs.

O1 = net expectancy in R per trade (mean r_mult, end-of-data positions marked to last close, as logged).
O2 (H-F1..H-F4) = share of MFE given back = 1 - sum(realised R) / sum(MFE R) (lower is better).
O2 (H-F5..H-F7) = net CAGR / |net max drawdown| (higher is better; p-value from the random-order draws).
Bootstrap: instrument-clustered, same resampled instrument multiplicities applied to both arms."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..a06c import stats
from . import DAILY_WINDOWS, MIN_N, Q_FDR


def o1(tr: pd.DataFrame) -> float:
    return float(tr["r_mult"].mean()) if len(tr) else float("nan")


def o2_giveback(tr: pd.DataFrame) -> float:
    s = tr["mfe_r"].sum()
    return float(1.0 - tr["r_mult"].sum() / s) if len(tr) and s > 0 else float("nan")


def _per_inst(tr: pd.DataFrame, u: np.ndarray):
    idx = np.searchsorted(u, tr["tk"].to_numpy())
    n = np.bincount(idx, minlength=len(u)).astype(float)
    sr = np.bincount(idx, weights=tr["r_mult"].to_numpy(), minlength=len(u))
    sm = np.bincount(idx, weights=tr["mfe_r"].to_numpy(), minlength=len(u))
    return n, sr, sm


def bootstrap_pair(alt: pd.DataFrame, ref: pd.DataFrame, n_boot: int, seed: int) -> dict:
    """Alternative minus reference. One-sided p: (1 + resamples with difference NOT in the stated direction) / (B + 1);
    O1 stated direction > 0, O2 (give-back) stated direction < 0. NaN resamples count as not in the direction."""
    u = np.union1d(alt["tk"].to_numpy(), ref["tk"].to_numpy())
    counts = stats.boot_counts(len(u), n_boot, seed).astype(float)
    na, sra, sma = _per_inst(alt, u)
    nr, srr, smr = _per_inst(ref, u)
    with np.errstate(invalid="ignore", divide="ignore"):
        b1 = (counts @ sra) / (counts @ na) - (counts @ srr) / (counts @ nr)
        b2 = (1 - (counts @ sra) / (counts @ sma)) - (1 - (counts @ srr) / (counts @ smr))
    d1 = o1(alt) - o1(ref)
    d2 = o2_giveback(alt) - o2_giveback(ref)
    return {"O1_diff": d1, "O1_ci95": [float(np.nanpercentile(b1, 2.5)), float(np.nanpercentile(b1, 97.5))],
            "O1_p": float((1 + np.sum(~(b1 > 0))) / (n_boot + 1)),
            "O2_diff": d2, "O2_ci95": [float(np.nanpercentile(b2, 2.5)), float(np.nanpercentile(b2, 97.5))],
            "O2_p": float((1 + np.sum(~(b2 < 0))) / (n_boot + 1)), "instruments_in_resample_set": int(len(u))}


def window_signs(alt: pd.DataFrame, ref: pd.DataFrame, dates: pd.DatetimeIndex, full_sign: float) -> dict:
    rows = []
    for a, b in DAILY_WINDOWS:
        lo, hi = dates.searchsorted(pd.Timestamp(a)), dates.searchsorted(pd.Timestamp(b), side="right") - 1
        xa = alt[(alt["ep"] >= lo) & (alt["ep"] <= hi)]
        xr = ref[(ref["ep"] >= lo) & (ref["ep"] <= hi)]
        row = {"window": f"{a[:4]}-{b[:4]}", "trades_alt": len(xa), "trades_ref": len(xr)}
        if len(xa) < MIN_N or len(xr) < MIN_N:
            row["insufficient_sample"] = True
        else:
            d = o1(xa) - o1(xr)
            row.update(insufficient_sample=False, O1_alt=o1(xa), O1_ref=o1(xr), O1_diff=d, same_sign=bool(np.sign(d) == np.sign(full_sign)))
        rows.append(row)
    ev = [r for r in rows if not r["insufficient_sample"]]
    ok = sum(r["same_sign"] for r in ev)
    return {"windows": rows, "evaluable": len(ev), "same_sign": int(ok), "pass": bool(len(ev) >= 4 and ok >= 4)}


def top_instruments(ref: pd.DataFrame, k: int) -> np.ndarray:
    return ref.groupby("tk")["pnl"].sum().sort_values(ascending=False).head(k).index.to_numpy()


def sign_checks(alt: pd.DataFrame, ref: pd.DataFrame, full_sign: float) -> dict:
    """(f) closed trades only and (g) top-1 / top-5 reference instruments removed from both arms."""
    out = {}
    def sg(a, r):
        if len(a) < MIN_N or len(r) < MIN_N:
            return {"insufficient_sample": True, "trades_alt": len(a), "trades_ref": len(r)}
        d = o1(a) - o1(r)
        return {"insufficient_sample": False, "O1_diff": d, "same_sign": bool(np.sign(d) == np.sign(full_sign)), "trades_alt": len(a), "trades_ref": len(r)}
    out["closed_only"] = sg(alt[alt["rsn"] != 5], ref[ref["rsn"] != 5])
    for k in (1, 5):
        top = top_instruments(ref, k)
        out[f"without_top{k}"] = sg(alt[~alt["tk"].isin(top)], ref[~ref["tk"].isin(top)])
    return out


def top5_share(tr: pd.DataFrame):
    tot = tr["pnl"].sum()
    if tot <= 0:
        return None
    return float(tr.groupby("tk")["pnl"].sum().sort_values(ascending=False).head(5).sum() / tot)


def adjust(p: dict[str, float], family: int = 14) -> dict:
    """p: raw p-values of the tests that have one (insufficient-sample tests are excluded). BH / BY use m = len(p);
    Bonferroni uses the registered family size (14). `BH_m14`, `BY_m14` are sensitivity columns (all 14 slots, excluded
    tests counted as p = 1)."""
    keys = list(p)
    v = np.array([p[k] for k in keys], float)
    if len(v) == 0:
        return {"keys": [], "raw": [], "BH": [], "BY": [], "Bonferroni": [], "BH_m14": [], "BY_m14": [], "excluded": family}
    pad = np.r_[v, np.ones(family - len(v))] if len(v) < family else v
    return {"keys": keys, "raw": v.tolist(), "BH": stats.bh(v).tolist(), "BY": stats.by(v).tolist(),
            "Bonferroni": np.minimum(1.0, v * family).tolist(), "BH_m14": stats.bh(pad)[: len(v)].tolist(),
            "BY_m14": stats.by(pad)[: len(v)].tolist(), "excluded": family - len(v)}


def verdict(h: str, d: dict, adj: dict) -> dict:
    """Pre-registered rule pr-0.5 §3.3 (a)-(g). `d` holds the evidence for one hypothesis."""
    if d.get("insufficient_sample"):
        return {"label": "insufficient sample"}
    i1, i2 = adj["keys"].index(f"{h}-O1"), (adj["keys"].index(f"{h}-O2") if f"{h}-O2" in adj["keys"] else None)
    bh, by_, bf = adj["BH"][i1], adj["BY"][i1], adj["Bonferroni"][i1]
    dir1 = d["O1_diff"] > 0
    a_bh = bool(dir1 and bh <= Q_FDR)
    a_all = bool(a_bh and by_ <= Q_FDR and bf <= Q_FDR)
    b = bool(d["O2_in_direction"])
    c = bool(d["windows"]["pass"])
    dd = bool(d["cost_2x"]["same_sign"]) if not d["cost_2x"].get("insufficient_sample") else False
    e = bool(d["control_e"]) if d["family"] == "order" else True  # exit family: the comparator is the tested difference itself (a)
    s = d["sign_checks"]
    f = bool((not s["closed_only"]["insufficient_sample"]) and s["closed_only"]["same_sign"])
    g = bool(all((not s[k]["insufficient_sample"]) and s[k]["same_sign"] for k in ("without_top1", "without_top5")))
    others = b and c and dd and e and f and g
    if a_all and others:
        label = "evidence consistent with H"
    elif a_bh and others:
        label = "weak evidence"
    elif d["family"] == "order" and not e:  # pr-0.5 §3.3 (e): rule text, applied literally to the ordering family
        label = "no evidence beyond the universe's own bias"
    else:
        label = "not supported"
    return {"label": label, "a_O1_direction": bool(dir1), "a_BH": a_bh, "a_BH_BY_Bonferroni": a_all,
            "b_O2_direction": b, "c_windows": c, "d_2x_costs_same_sign": dd, "e_control": e, "f_closed_only": f, "g_without_top1_top5": g,
            "O1_BH": bh, "O1_BY": by_, "O1_Bonferroni": bf, "O1_BH_m14": adj["BH_m14"][i1],
            "O2_adjusted": None if i2 is None else {"BH": adj["BH"][i2], "BY": adj["BY"][i2], "Bonferroni": adj["Bonferroni"][i2]},
            "cost_sensitive": not dd}
