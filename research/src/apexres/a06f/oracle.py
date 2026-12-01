"""S6 oracle orderings: realised pre-cost R multiple of each candidate (FUTURE information). ORACLE, NOT A RULE.
Upper / lower bracket only; never a hypothesis, never achievable. Not importable from the hypothesis path."""
from __future__ import annotations

import numpy as np

LABEL = "ORACLE-NOT-A-RULE"


def realised_r_pre_cost(t) -> np.ndarray:
    return ((t["xpx"] - t["fill"]) / (t["fill"] - t["st0"])).to_numpy(float)


def make_oracle_fn(best_first: bool):
    def fn(ctx, t):
        r = realised_r_pre_cost(t)
        r = np.where(np.isfinite(r), r, 0.0)
        return -r if best_first else r
    return fn
