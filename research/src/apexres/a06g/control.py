"""Random-subset control (pr-0.6 §3.2). Pure functions; no market data is read.

Draw d for arm a: n_arm distinct candidates, uniform without replacement from the arm's pool of candidate rows.
The seed is derived from the base seed 20261201, the draw number d and the arm index (1 = H-G1, 2 = H-G2), recorded."""
from __future__ import annotations

import numpy as np

from . import SEED_BASE


def seed_sequence(d: int, arm_idx: int) -> list[int]:
    return [SEED_BASE, int(d), int(arm_idx)]


def draw(n_pool: int, n_arm: int, d: int, arm_idx: int) -> np.ndarray:
    """Ascending row positions (so the replay order of the sorted candidate table is kept: same-bar ties by the
    reference priority). Distinct by construction."""
    if not 0 < n_arm <= n_pool:
        raise ValueError(f"n_arm {n_arm} not in 1..{n_pool}")
    rng = np.random.default_rng(np.random.SeedSequence(seed_sequence(d, arm_idx)))
    return np.sort(rng.choice(n_pool, size=n_arm, replace=False)).astype(np.int64)
