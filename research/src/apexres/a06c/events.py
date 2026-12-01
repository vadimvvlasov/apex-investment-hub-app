"""Part B event study (pr-0.4 §3.3): forward outcomes O1 / O2 of selected vs rest, pooled over
(instrument, decision month) pairs. Outcomes start at the first bar after the decision month-end
(no same-close entry); decision months are limited so that the window ends <= 2017-12."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import FWD, N_BOOT
from .features import monthly_returns
from .stats import boot_counts, weighted_median_sorted

MIN_N = 30
FOLDS = [("2006-01-01", "2009-12-31"), ("2010-01-01", "2013-12-31"), ("2014-01-01", "2017-12-31")]


class PairTable:
    """All scored (instrument, decision month) pairs with their forward outcomes."""

    def __init__(self, panel, mo, scored: np.ndarray, first_dec: int, last_dec: int, fwd: int = FWD):
        tr = panel.bench["SP500_TR"][3]
        trm = tr[mo.end_pos]
        rm = np.full(len(trm), np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            rm[1:] = trm[1:] / trm[:-1] - 1.0
        self.rm = rm
        R = monthly_returns(mo.C)
        with np.errstate(invalid="ignore", divide="ignore"):
            Rfirst = mo.C / mo.O - 1.0  # first forward month entered at its first open
        jmax = last_dec - fwd
        S = scored.copy()
        S[:, :first_dec] = False
        S[:, jmax + 1:] = False
        k, j = np.nonzero(S)
        self.k, self.j = k.astype(np.int64), j.astype(np.int64)
        pos0 = mo.end_pos[j]
        ep = pos0 + 1
        xp = mo.end_pos[j + fwd]
        with np.errstate(invalid="ignore", divide="ignore"):
            sret = panel.C[k, xp] / panel.O[k, ep] - 1.0
            bret = tr[xp] / tr[pos0] - 1.0
        self.exc = sret - bret
        jj = j[:, None] + 1 + np.arange(fwd)[None, :]
        Rp = R[k[:, None], jj].copy()
        Rp[:, 0] = Rfirst[k, j + 1]
        rmf = rm[jj]
        down = np.isfinite(rmf) & (rmf < 0) & np.isfinite(Rp)
        self.num = np.where(down, Rp, 0.0).sum(1)
        self.den = np.where(down, rmf, 0.0).sum(1)
        self.date = mo.end_dates[j]
        self.year = np.asarray(self.date.year)
        _, self.inst = np.unique(k, return_inverse=True)
        self.n_inst = int(self.inst.max()) + 1 if len(k) else 0
        self.n_decision_months = int(jmax - first_dec + 1)

    def flags(self, sel: np.ndarray) -> np.ndarray:
        return sel[self.k, self.j]


def _wmed_sorted(vals, inst, order):
    return vals[order], inst[order]


def evaluate(pt: PairTable, selflag: np.ndarray, counts: np.ndarray) -> dict:
    """O1 and O2 for one selected set with instrument-clustered bootstrap (multiplicities `counts`)."""
    ok = np.isfinite(pt.exc)
    out = {}
    groups = {}
    for name, g in (("sel", selflag), ("rest", ~selflag)):
        idx = np.flatnonzero(g & ok)
        o = np.argsort(pt.exc[idx], kind="stable")
        groups[name] = (pt.exc[idx][o], pt.inst[idx][o])
        v = groups[name][0]
        out[f"{name}_n"] = int(len(idx))
        out[f"{name}_instruments"] = int(len(np.unique(pt.inst[idx])))
        out[f"{name}_median_exc"] = float(np.median(v)) if len(v) else None
        out[f"{name}_mean_exc"] = float(v.mean()) if len(v) else None
        out[f"{name}_hit_rate"] = float((v > 0).mean()) if len(v) else None
    insufficient = out["sel_n"] < MIN_N or out["rest_n"] < MIN_N
    out["insufficient_sample"] = bool(insufficient)
    if insufficient:
        return out
    o1 = out["sel_median_exc"] - out["rest_median_exc"]
    B = counts.shape[0]
    b1 = np.empty(B)
    for b in range(B):
        c = counts[b]
        m = []
        for name in ("sel", "rest"):
            v, ins = groups[name]
            m.append(weighted_median_sorted(v, c[ins]))
        b1[b] = m[0] - m[1]
    out["O1"] = o1
    out["O1_ci95"] = [float(np.nanpercentile(b1, 2.5)), float(np.nanpercentile(b1, 97.5))]
    out["O1_p"] = float((1 + np.sum(b1 <= 0)) / (B + 1))  # one-sided: H says selected > rest
    # O2: pooled downside capture, selected minus rest (H says lower)
    def cap(g):
        ns = np.bincount(pt.inst[g], weights=pt.num[g], minlength=pt.n_inst)
        ds = np.bincount(pt.inst[g], weights=pt.den[g], minlength=pt.n_inst)
        return ns, ds
    ns_s, ds_s = cap(selflag)
    ns_r, ds_r = cap(~selflag)
    cs, cr = ns_s.sum() / ds_s.sum(), ns_r.sum() / ds_r.sum()
    out["sel_capture"], out["rest_capture"], out["O2"] = float(cs), float(cr), float(cs - cr)
    cf = counts.astype(float)
    b2 = (cf @ ns_s) / (cf @ ds_s) - (cf @ ns_r) / (cf @ ds_r)
    out["O2_ci95"] = [float(np.percentile(b2, 2.5)), float(np.percentile(b2, 97.5))]
    out["O2_p"] = float((1 + np.sum(b2 >= 0)) / (B + 1))  # one-sided: H says selected capture < rest
    # concentration of the selected group's excess return (event-level reading of §5.4, see report)
    sel_ok = selflag & ok
    contrib = np.bincount(pt.inst[sel_ok], weights=pt.exc[sel_ok], minlength=pt.n_inst)
    tot = contrib.sum()
    top5 = np.sort(contrib)[::-1][:5].sum()
    out["top5_share_of_selected_excess_sum"] = float(top5 / tot) if tot > 0 else None
    out["concentrated_event_level"] = bool(tot > 0 and top5 / tot > 0.5)
    return out


def point_o1_o2(pt: PairTable, selflag: np.ndarray) -> dict:
    """Point estimates only (no bootstrap): used for folds, years, controls and sensitivity fractions."""
    ok = np.isfinite(pt.exc)
    s, r = selflag & ok, (~selflag) & ok
    d = {"sel_n": int(s.sum()), "rest_n": int(r.sum())}
    if d["sel_n"] < MIN_N or d["rest_n"] < MIN_N:
        d["insufficient_sample"] = True
        return d
    d["insufficient_sample"] = False
    d["sel_median_exc"], d["rest_median_exc"] = float(np.median(pt.exc[s])), float(np.median(pt.exc[r]))
    d["O1"] = d["sel_median_exc"] - d["rest_median_exc"]
    with np.errstate(invalid="ignore", divide="ignore"):
        d["O2"] = float(pt.num[selflag].sum() / pt.den[selflag].sum() - pt.num[~selflag].sum() / pt.den[~selflag].sum())
    return d


def subset(pt: PairTable, mask: np.ndarray) -> PairTable:
    q = object.__new__(PairTable)
    for a in ("k", "j", "exc", "num", "den", "inst"):
        setattr(q, a, getattr(pt, a)[mask])
    q.date, q.year = pt.date[mask], pt.year[mask]
    q.n_inst = pt.n_inst
    return q


def by_fold(pt: PairTable, selflag: np.ndarray) -> list[dict]:
    out = []
    for i, (a, b) in enumerate(FOLDS):
        m = (pt.date >= pd.Timestamp(a)) & (pt.date <= pd.Timestamp(b))
        d = point_o1_o2(subset(pt, m), selflag[m])
        d["fold"] = f"{a[:4]}-{b[:4]}"
        out.append(d)
    return out


def by_year(pt: PairTable, selflag: np.ndarray) -> dict:
    out = {}
    for y in sorted(set(pt.year.tolist())):
        m = pt.year == y
        d = point_o1_o2(subset(pt, m), selflag[m])
        out[int(y)] = d
    return out


def control_o1(pt: PairTable, draws: list[np.ndarray]) -> np.ndarray:
    """O1 point estimate (random subset minus rest) per draw."""
    vals = []
    ok = np.isfinite(pt.exc)
    for m in draws:
        f = m[pt.k, pt.j]
        s, r = f & ok, (~f) & ok
        vals.append(np.median(pt.exc[s]) - np.median(pt.exc[r]) if s.sum() >= MIN_N and r.sum() >= MIN_N else np.nan)
    return np.array(vals)


def default_counts(pt: PairTable, seed: int, n_boot: int = N_BOOT) -> np.ndarray:
    return boot_counts(pt.n_inst, n_boot, seed)
