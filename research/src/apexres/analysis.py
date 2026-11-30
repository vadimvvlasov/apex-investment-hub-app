"""Post-run analysis over saved run results (protocol §5.3-§5.4). All cut-offs are protocol APEX-PROPOSAL values.

A configuration is `robust` (plateau) if (a) its primary objective is within 20 % (relative) of the block's
best OR inside the best's 95 % interval, (b) >= 75 % of its neighbours also meet (a), (c) its primary has the
same sign in >= 4 of 5 Daily folds (2 of 3 Monthly folds). The best configuration failing (b) or (c) is an
`isolated peak`. Nothing here selects a value; it labels evidence."""
from __future__ import annotations

import itertools

import numpy as np

REL = 0.20
NEIGH_SHARE = 0.75
UNSTABLE_RHO = 0.3
CONCENTRATED = 0.5


def _within(v, best, ci):
    if v is None or best is None or np.isnan(v) or np.isnan(best):
        return False
    if abs(v - best) <= REL * abs(best):
        return True
    return ci is not None and ci[0] <= v <= ci[1]


def neighbours(params: list[dict], numeric_keys: list[str]) -> list[list[int]]:
    """Index lists of grid neighbours: one grid step in exactly one numeric parameter, all else equal.
    Categorical switches (every other key) must be equal and are never neighbours."""
    grids = {k: sorted({_key(p[k]) for p in params}) for k in numeric_keys}
    keys = sorted(params[0])
    idx = {tuple(_key(p[k]) for k in keys): i for i, p in enumerate(params)}
    out = []
    for p in params:
        nb = []
        for k in numeric_keys:
            g = grids[k]
            pos = g.index(_key(p[k]))
            for q in (pos - 1, pos + 1):
                if 0 <= q < len(g):
                    t = tuple(g[q] if kk == k else _key(p[kk]) for kk in keys)
                    if t in idx:
                        nb.append(idx[t])
        out.append(nb)
    return out


def _key(v):
    return (-1, 0.0) if v is None else (0, float(v)) if isinstance(v, (int, float, np.number)) and not isinstance(v, bool) else (1, str(v))


def plateau(values, cis, fold_values, neigh, need_folds: int, n_folds: int) -> dict:
    """values: primary per config (nan = insufficient); cis: (lo, hi) or None; fold_values: list per config of
    fold primaries; neigh: neighbour index lists. Returns per-config flags and the isolated-peak id."""
    v = np.array([np.nan if x is None else x for x in values], dtype=float)
    ok = ~np.isnan(v)
    if not ok.any():
        return {"best": None, "robust": [False] * len(v), "isolated_peak": None}
    b = int(np.nanargmax(v))
    best, ci = v[b], cis[b]
    a = [bool(ok[i]) and _within(v[i], best, ci) for i in range(len(v))]
    robust, nb_ok, same = [], [], []
    for i in range(len(v)):
        nbs = [j for j in neigh[i] if ok[j]]
        share = (sum(a[j] for j in nbs) / len(nbs)) if nbs else 0.0
        nb_ok.append(share >= NEIGH_SHARE)
        fv = [x for x in fold_values[i] if x is not None and not np.isnan(x)]
        s = sum(np.sign(x) == np.sign(v[i]) for x in fv) if ok[i] else 0
        same.append(len(fv) >= n_folds and s >= need_folds)
        robust.append(a[i] and nb_ok[i] and same[i])
    peak = b if not (nb_ok[b] and same[b]) else None
    return {"best": b, "a": a, "neighbours_ok": nb_ok, "sign_ok": same, "robust": robust, "isolated_peak": peak}


def spearman(x, y) -> float | None:
    x, y = np.asarray(x, float), np.asarray(y, float)
    m = ~(np.isnan(x) | np.isnan(y))
    if m.sum() < 3:
        return None
    rx = np.argsort(np.argsort(x[m])).astype(float)
    ry = np.argsort(np.argsort(y[m])).astype(float)
    if rx.std() == 0 or ry.std() == 0:
        return None
    return float(np.corrcoef(rx, ry)[0, 1])


def instability(fold_primary: np.ndarray) -> dict:
    """fold_primary: (configs, folds). Spearman between consecutive folds; `unstable` if < 0.3."""
    rhos = [spearman(fold_primary[:, i], fold_primary[:, i + 1]) for i in range(fold_primary.shape[1] - 1)]
    return {"rho": rhos, "unstable": [r is None or r < UNSTABLE_RHO for r in rhos]}


def train_best_below_median(train_primary: np.ndarray, valid_primary: np.ndarray) -> list[bool]:
    """Per fold: does the train-best configuration rank below the median in its validation window?"""
    out = []
    for f in range(train_primary.shape[1]):
        t, v = train_primary[:, f], valid_primary[:, f]
        if np.isnan(t).all():
            out.append(True)
            continue
        b = int(np.nanargmax(t))
        med = np.nanmedian(v)
        out.append(bool(np.isnan(v[b]) or v[b] < med))
    return out


def concentrated(top5_share) -> bool | None:
    return None if top5_share is None else bool(top5_share > CONCENTRATED)


def cost_sensitive(primary_1x, primary_2x) -> bool:
    """A result that leaves the 20 % band of its own 1x value or changes sign at 2x costs."""
    if primary_1x is None or primary_2x is None:
        return True
    return np.sign(primary_1x) != np.sign(primary_2x) or abs(primary_2x - primary_1x) > REL * abs(primary_1x)


def heatmap_pairs(numeric_keys):
    return list(itertools.combinations(numeric_keys, 2))
