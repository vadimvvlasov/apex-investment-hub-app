"""Equity rebuilt from a stored trade log WITHOUT re-simulating cash or caps (pr-0.6 §3.3 (f), (g), §8 point 4).

Trade j contributes, relative to the initial capital, shares * last_close(t) - shares * entry cost for ep <= t < xp
(last close carried forward over missing bars, as the replay does), and its realised pnl from xp on (end-of-data
positions exit at the last bar). With every trade of a run kept, the result equals the stored equity curve (tested);
with trades removed it is a stated approximation (the freed cash is not redeployed, no cap changes)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .. import portfolio as pf


def rebuild_equity(trades: pd.DataFrame, C: np.ndarray, T: int, t0: int, cm: float = 1.0) -> np.ndarray:
    eq = np.full(T, np.nan)
    delta = np.zeros(T)
    for tk, ep, xp, sh, epx, pnl in zip(trades["tk"].to_numpy(), trades["ep"].to_numpy(), trades["xp"].to_numpy(),
                                        trades["shares"].to_numpy(), trades["epx"].to_numpy(), trades["pnl"].to_numpy()):
        xp = min(int(xp), T)
        ep = int(ep)
        if ep >= xp:
            continue
        cost = sh * epx * (1.0 + cm * pf.COMMISSION)
        c = C[tk, ep:xp].astype(float)
        # carry the last close forward; before any close the entry price is the mark
        idx = np.where(np.isnan(c), 0, np.arange(len(c)))
        idx = np.maximum.accumulate(idx)
        carried = np.where(np.isnan(c[idx]), epx, c[idx])
        delta[ep:xp] += sh * carried - cost
        if xp < T:
            delta[xp:] += pnl
    eq[t0:] = pf.EQUITY0 + delta[t0:]
    return eq
