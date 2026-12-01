"""Selection rule (pr-0.4 §3.2): at each decision month rank scored instruments, selected = top third.
Ties are broken by instrument index (stable, deterministic). Random-subset controls (pr-0.4 §5)."""
from __future__ import annotations

import math

import numpy as np

from . import CHARS, HYPOTHESES, N_DRAWS, SEED_CTRL, TERCILE


def n_selected(n: int, frac: float = TERCILE) -> int:
    """Size of the selected group among n scored instruments: ceil(n * frac) (implementation reading of
    'top third by rank'; at n >= 100 the difference to rounding is at most one instrument)."""
    return int(math.ceil(n * frac - 1e-12)) if n > 0 else 0


def top_fraction(score: np.ndarray, scored: np.ndarray, frac: float = TERCILE) -> np.ndarray:
    """(N, Tm) bool: per column, the top `frac` of scored instruments by score (higher = better)."""
    N, T = score.shape
    sel = np.zeros((N, T), dtype=bool)
    for j in range(T):
        idx = np.flatnonzero(scored[:, j])
        if len(idx) == 0:
            continue
        order = np.lexsort((idx, -score[idx, j]))
        sel[idx[order[: n_selected(len(idx), frac)]], j] = True
    return sel


def hypothesis_sets(feat: dict, frac: float = TERCILE) -> dict:
    """H1-H6 selected sets. H6 = top tercile of both C1 and C2 (intersection, no other combination)."""
    base = {c: top_fraction(feat[c], feat["scored"], frac) for c in CHARS}
    out = {}
    for h, cs in HYPOTHESES.items():
        m = base[cs[0]].copy()
        for c in cs[1:]:
            m &= base[c]
        out[h] = m
    return out


def random_subset(scored: np.ndarray, sizes: np.ndarray, seed_seq: np.random.SeedSequence) -> np.ndarray:
    """(N, Tm) bool: per column draw `sizes[j]` of the scored instruments uniformly without replacement."""
    N, T = scored.shape
    rng = np.random.default_rng(seed_seq)
    out = np.zeros((N, T), dtype=bool)
    for j in range(T):
        idx = np.flatnonzero(scored[:, j])
        k = int(min(sizes[j], len(idx)))
        if k > 0:
            out[rng.choice(idx, size=k, replace=False), j] = True
    return out


def control_sizes(scored: np.ndarray, h6_sel: np.ndarray) -> dict:
    return {"T": np.array([n_selected(int(c)) for c in scored.sum(0)]), "H6": h6_sel.sum(0).astype(int)}


def control_draw(scored: np.ndarray, sizes: np.ndarray, kind: str, d: int) -> np.ndarray:
    """Draw d (0-based) of control kind 'T' (tercile size) or 'H6' (H6 selected-set size). Seeds are
    SeedSequence([SEED_CTRL, kind_id, d]) and recorded in manifests."""
    return random_subset(scored, sizes, np.random.SeedSequence([SEED_CTRL, {"T": 0, "H6": 1}[kind], d]))


def all_draws(scored, sizes_by_kind: dict, kind: str, n: int = N_DRAWS):
    return [control_draw(scored, sizes_by_kind[kind], kind, d) for d in range(n)]


def to_daily(sel: np.ndarray, end_pos: np.ndarray, T: int) -> np.ndarray:
    """Monthly selection -> daily mask: value of the most recent completed month-end <= day t."""
    idx = np.searchsorted(end_pos, np.arange(T), side="right") - 1
    out = np.zeros((sel.shape[0], T), dtype=bool)
    ok = idx >= 0
    out[:, ok] = sel[:, idx[ok]]
    return out
