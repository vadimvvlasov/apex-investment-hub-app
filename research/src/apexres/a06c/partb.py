"""Part B orchestration: inputs (features, scored set, H1-H6 selected sets, controls) and the event study
with multiple-testing correction and the pre-registered verdict rule (pr-0.4 §3.3-3.4)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import HYPOTHESES, N_BOOT, N_DRAWS, Q_FDR, SEED_BOOT, SEED_CTRL, features, selection, stats
from .events import PairTable, by_fold, by_year, control_o1, default_counts, evaluate, point_o1_o2


def index_returns(panel, mo) -> np.ndarray:
    tr = panel.bench["SP500_TR"][3][mo.end_pos]
    rm = np.full(len(tr), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        rm[1:] = tr[1:] / tr[:-1] - 1.0
    return rm


class Inputs:
    """Everything derived from one panel (point-in-time; development period only)."""

    def __init__(self, ctx, hist_years: int = 10):
        self.ctx = ctx
        self.mo = ctx.mo
        self.rm = index_returns(ctx.p, ctx.mo)
        self.feat = features.compute(ctx.mo.C, self.rm)
        self.elig_m = ctx.elig_m(hist_years)
        self.scored = self.feat["scored"] & self.elig_m
        feat = {**self.feat, "scored": self.scored}
        self.sets = selection.hypothesis_sets(feat)
        self.sizes = selection.control_sizes(self.scored, self.sets["H6"])
        self.first_dec, self.last_dec = ctx.first_dec, ctx.last_dec

    def draws(self, kind: str, n: int = N_DRAWS):
        return selection.all_draws(self.scored, self.sizes, kind, n)

    def availability(self) -> pd.DataFrame:
        j = np.arange(self.first_dec, self.last_dec + 1)
        mo = self.mo
        idx_ok = features.index_window_state(self.rm)
        have = np.isfinite(mo.C)
        rows = []
        for jj in j:
            elig = self.elig_m[:, jj] & have[:, jj]
            sc = self.scored[:, jj]
            unk = elig & ~sc
            rows.append({"decision_month_end": str(mo.end_dates[jj].date()), "u0_with_valid_close": int(have[:, jj].sum()),
                         "eligible_pit": int(elig.sum()), "scored": int(sc.sum()), "unknown_eligible": int(unk.sum()),
                         "unknown_reason": ("fewer than 12 index-down months or unknown index month in W (all)"
                                            if not idx_ok[jj] else "unknown stock return in W (missing bar in some month)"),
                         "selected_tercile": int(self.sets["H1"][:, jj].sum()), "selected_H6": int(self.sets["H6"][:, jj].sum())})
        return pd.DataFrame(rows)


def adjusted(ps: dict) -> dict:
    keys = list(ps)
    p = np.array([ps[k] for k in keys])
    return {"keys": keys, "raw": p.tolist(), "BH": stats.bh(p).tolist(), "BY": stats.by(p).tolist(),
            "Bonferroni": stats.bonferroni(p).tolist()}


def run_event_study(inp: Inputs, n_boot: int = N_BOOT, n_draws: int = N_DRAWS) -> dict:
    ctx = inp.ctx
    pt = PairTable(ctx.p, ctx.mo, inp.scored, inp.first_dec, inp.last_dec)
    counts = default_counts(pt, SEED_BOOT, n_boot)
    ctrl = {"T": inp.draws("T", n_draws), "H6": inp.draws("H6", n_draws)}
    res = {"n_pairs": int(len(pt.k)), "n_decision_months": pt.n_decision_months, "n_instruments": pt.n_inst,
           "bootstrap": {"resamples": n_boot, "seed": SEED_BOOT, "unit": "instrument"},
           "control": {"draws": n_draws, "seed_base": SEED_CTRL},
           "hypotheses": {}}
    ps = {}
    for h in HYPOTHESES:
        sel = inp.sets[h]
        f = pt.flags(sel)
        ev = evaluate(pt, f, counts)
        kind = "H6" if h == "H6" else "T"
        cv = control_o1(pt, ctrl[kind])
        if not ev["insufficient_sample"]:
            fin = cv[np.isfinite(cv)]
            ev["control"] = {"kind": kind, "draws": int(len(fin)), "mean": float(fin.mean()), "p50": float(np.percentile(fin, 50)),
                             "p95": float(np.percentile(fin, 95)), "max": float(fin.max()),
                             "selected_above_p95": bool(ev["O1"] > np.percentile(fin, 95)),
                             "empirical_p": float((1 + np.sum(fin >= ev["O1"])) / (len(fin) + 1))}
            ps[f"{h}-O1"] = ev["O1_p"]
            ps[f"{h}-O2"] = ev["O2_p"]
        ev["folds"] = by_fold(pt, f)
        ev["by_year"] = by_year(pt, f)
        if h != "H6":  # sensitivity fractions: point estimates only, no hypothesis, no verdict (PO answer 2)
            sens = {}
            for frac in (0.25, 1 / 3, 0.5):
                alt = selection.top_fraction(inp.feat[HYPOTHESES[h][0]], inp.scored, frac)
                sens[f"top_{frac:.3f}"] = point_o1_o2(pt, pt.flags(alt))
            ev["sensitivity_fractions"] = sens
        res["hypotheses"][h] = ev
    res["adjusted"] = adjusted(ps)
    adj = dict(zip(res["adjusted"]["keys"], zip(res["adjusted"]["BH"], res["adjusted"]["BY"], res["adjusted"]["Bonferroni"])))
    for h, ev in res["hypotheses"].items():
        if ev["insufficient_sample"]:
            ev["verdict"] = {"label": "insufficient sample"}
        else:
            ev["verdict"] = verdict(ev, adj[f"{h}-O1"], adj[f"{h}-O2"])
    return res


def verdict(ev: dict, a1: tuple, a2: tuple) -> dict:
    """Pre-registered rule (pr-0.4 §3.3 a-e). a1 / a2 = (BH, BY, Bonferroni) adjusted p of O1 / O2.
    Cut-offs APEX-PROPOSAL; the 0.10 level is applied to every column. The label is driven by O1."""
    bh1, by1, bf1 = a1
    a_bh = ev["O1"] > 0 and bh1 <= Q_FDR
    a_all = a_bh and by1 <= Q_FDR and bf1 <= Q_FDR
    b = ev["O2"] < 0
    folds_pos = sum(1 for f in ev["folds"] if not f.get("insufficient_sample") and f["O1"] > 0)
    c = folds_pos >= 2
    d = bool(ev["control"]["selected_above_p95"])
    e = (ev["concentrated_event_level"] is False) and ev["O1_ci95"][0] > 0
    others = b and c and d and e
    if a_all and others:
        label = "evidence consistent with H"
    elif a_bh and others:
        label = "weak evidence"
    else:
        label = "not supported"
    return {"label": label, "a_bh": bool(a_bh), "a_by_bonf_too": bool(a_all), "b_O2_direction": bool(b),
            "c_folds_positive": int(folds_pos), "c": bool(c), "d_above_random_p95": d,
            "e_not_concentrated_and_ci_above_zero": bool(e), "O2_adjusted_p": {"BH": a2[0], "BY": a2[1], "Bonferroni": a2[2]}}
