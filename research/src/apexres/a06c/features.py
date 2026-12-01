"""Price-derived characteristics C1-C5 (pr-0.4 §3.2) computed point-in-time from monthly bars.

Every value at decision month j uses only monthly returns / closes with bar index <= j (completed bars).
NaN = unknown; a stock is scored only when its window holds 36 valid returns and the index window holds
>= MIN_DOWN down months (pr-0.4 §3.1). Nothing is filled or interpolated."""
from __future__ import annotations

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv

from . import CHARS, MIN_DOWN, W


def monthly_returns(C: np.ndarray) -> np.ndarray:
    """(N, Tm) month-end to month-end returns; column 0 and any return with an unknown close are NaN."""
    R = np.full(C.shape, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        R[:, 1:] = C[:, 1:] / C[:, :-1] - 1.0
    return R


def index_window_state(rm: np.ndarray, w: int = W, min_down: int = MIN_DOWN):
    """Per window end j (length Tm): window valid and has >= min_down index-down months."""
    T = len(rm)
    ok = np.zeros(T, dtype=bool)
    if T >= w:
        rmw = swv(rm, w)
        ok[w - 1:] = (~np.isnan(rmw).any(1)) & ((rmw < 0).sum(1) >= min_down)
    return ok


def compute(C: np.ndarray, rm: np.ndarray, w: int = W, min_down: int = MIN_DOWN, block: int = 96) -> dict:
    """C: (N, Tm) monthly closes (adjusted mode), rm: (Tm,) index monthly returns.
    Returns {"C1".."C5": (N, Tm) scores (higher = better), "scored": (N, Tm) bool}."""
    N, T = C.shape
    out = {k: np.full((N, T), np.nan) for k in CHARS}
    scored = np.zeros((N, T), dtype=bool)
    if T < w + 1:
        return {**out, "scored": scored}
    R = monthly_returns(C)
    iw_ok = index_window_state(rm, w, min_down)[w - 1:]  # (T-w+1,)
    rmw = swv(rm, w)  # (T', w) window i ends at j = i + w - 1
    rm_ok = ~np.isnan(rmw).any(1)
    rmz = np.where(np.isnan(rmw), 0.0, rmw)
    down = (rmw < 0).astype(float)
    nd = down.sum(1)
    nd_safe = np.where(nd > 0, nd, 1.0)
    idx_cum = np.where(rm_ok, np.prod(1.0 + rmz, axis=1) - 1.0, np.nan)
    mean_m = (rmz * down).sum(1) / nd_safe
    mx = mean_m[:, None]
    varx = (down * (rmz - mx) ** 2).sum(1)
    Cp = np.concatenate([np.full((N, 1), np.nan), C], axis=1)  # window i: closes C[i-1 .. i+w-1]
    for a in range(0, N, block):
        b = min(N, a + block)
        Rw = swv(R[a:b], w, axis=1)  # (nb, T', w)
        valid = (~np.isnan(Rw).any(-1)) & iw_ok[None, :]
        Rz = np.where(np.isnan(Rw), 0.0, Rw)
        c1 = np.prod(1.0 + Rz, axis=-1) - 1.0 - idx_cum[None, :]
        my = (Rz * down[None]).sum(-1) / nd_safe[None]
        with np.errstate(invalid="ignore", divide="ignore"):
            c2 = -(my / mean_m[None, :])
        cov = (down[None] * (rmz[None] - mx[None]) * (Rz - my[..., None])).sum(-1)
        with np.errstate(invalid="ignore", divide="ignore"):
            c3 = -(cov / varx[None, :])
        c5 = -Rz.std(axis=-1, ddof=1)
        Cw = swv(Cp[a:b], w + 1, axis=1)  # (nb, T', w+1)
        Cwz = np.where(np.isnan(Cw), 1.0, Cw)
        c4 = (Cwz / np.maximum.accumulate(Cwz, axis=-1) - 1.0).min(-1)
        for key, val in (("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5)):
            v = np.where(valid, val, np.nan)
            out[key][a:b, w - 1:] = v
        scored[a:b, w - 1:] = valid & np.isfinite(c1) & np.isfinite(c2) & np.isfinite(c3) & np.isfinite(c4) & np.isfinite(c5)
    for key in CHARS:
        out[key] = np.where(scored, out[key], np.nan)
    return {**out, "scored": scored}


def naive_one(Cs: np.ndarray, rm: np.ndarray, j: int, w: int = W):
    """Reference (slow, loop-free of vector tricks) computation for ONE instrument at decision month j.
    Used only by tests to check `compute`. Returns None if not scored."""
    lo = j - w + 1
    if lo < 1:
        return None
    cl = Cs[lo - 1: j + 1]
    r = cl[1:] / cl[:-1] - 1.0
    m = rm[lo: j + 1]
    if np.isnan(r).any() or np.isnan(m).any():
        return None
    d = m < 0
    if d.sum() < MIN_DOWN:
        return None
    c1 = float(np.prod(1 + r) - np.prod(1 + m))
    c2 = float(-(r[d].mean() / m[d].mean()))
    c3 = float(-(np.cov(r[d], m[d], ddof=1)[0, 1] / np.var(m[d], ddof=1)))
    peak = np.maximum.accumulate(cl)
    c4 = float((cl / peak - 1).min())
    c5 = float(-r.std(ddof=1))
    return {"C1": c1, "C2": c2, "C3": c3, "C4": c4, "C5": c5}
