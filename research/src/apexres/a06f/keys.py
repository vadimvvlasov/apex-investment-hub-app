"""Ordering keys (pr-0.5 §3.2) and the oracle keys (pr-0.5 §2 S6), kept in two separate places.

Hypothesis keys depend ONLY on (instrument, signal bar) and on arrays read at bars <= the signal bar
(ATR(7) and the high at the signal bar; monthly features at the latest completed month-end <= signal bar).
Ascending key = accepted first; `unknown` (not computable) = +inf = ranked last. Oracle keys are in
`oracle.py`, are not selectable as a hypothesis rule and use post-signal information."""
from __future__ import annotations

import numpy as np

from ..a06c import features, partb
from ..runner import Ctx

STOP_MULT = 4.0   # reference ATR(7) x 4 (S-2), pr-0.5 §3.2 / pr-0.3 §3.12
ATR_PERIOD = 7


class SignalKeys:
    """Signal-bar information for candidates. All lookups use bar index <= sb."""

    def __init__(self, ctx: Ctx):
        self.p = ctx.p
        self.end_pos = ctx.mo.end_pos
        self.atr = ctx.atr(ATR_PERIOD, "wilder")
        self.feat = features.compute(ctx.mo.C, partb.index_returns(ctx.p, ctx.mo))

    def month_idx(self, sb: np.ndarray) -> np.ndarray:
        """Index of the latest completed month-end <= signal bar (-1 if none)."""
        return np.searchsorted(self.end_pos, np.asarray(sb), side="right") - 1

    def trigger(self, tk, sb) -> np.ndarray:
        return self.p.H[np.asarray(tk), np.asarray(sb)]  # offset 0 in the reference: trigger = signal-bar high

    def stop_pct(self, tk, sb) -> np.ndarray:
        """Initial stop distance as % of the trigger level: ATR(7) x 4 at the signal bar (unknown = NaN)."""
        tk, sb = np.asarray(tk), np.asarray(sb)
        with np.errstate(invalid="ignore", divide="ignore"):
            return STOP_MULT * self.atr[tk, sb] / self.trigger(tk, sb) * 100.0

    def char(self, name: str, tk, sb) -> np.ndarray:
        tk = np.asarray(tk)
        j = self.month_idx(sb)
        out = np.full(len(tk), np.nan)
        ok = j >= 0
        out[ok] = self.feat[name][tk[ok], j[ok]]
        return out

    def score(self, name: str, tk, sb) -> np.ndarray:
        """Higher = better, per hypothesis: H-F5 stop %, H-F6 C1, H-F7 C5 (C5 = minus volatility, so the
        lowest-volatility name has the highest C5)."""
        if name == "stop_pct":
            return self.stop_pct(tk, sb)
        if name in ("C1", "C5"):
            return self.char(name, tk, sb)
        raise KeyError(name)


def order_key(sk: SignalKeys, name: str, tk, sb) -> np.ndarray:
    """Ascending sort key: best first; unknown last (+inf)."""
    s = sk.score(name, tk, sb)
    return np.where(np.isfinite(s), -s, np.inf)


def make_order_fn(sk: SignalKeys, name: str):
    """Engine hook. Receives only the (tk, sb) columns so no post-signal column can be read."""
    def fn(ctx, t):
        return order_key(sk, name, t["tk"].to_numpy(), t["sb"].to_numpy())
    return fn


def tie_and_unknown_counts(ep: np.ndarray, key: np.ndarray) -> dict:
    """Same-bar candidates with equal finite keys (deterministic fallback to the reference priority) and unknown keys."""
    n_unknown = int((~np.isfinite(key)).sum())
    fin = np.isfinite(key)
    pairs = np.stack([ep[fin], key[fin]], 1)
    if len(pairs) == 0:
        return {"tied_candidates": 0, "unknown_keys": n_unknown}
    _, inv, cnt = np.unique(pairs, axis=0, return_inverse=True, return_counts=True)
    return {"tied_candidates": int((cnt[inv.ravel()] > 1).sum()), "unknown_keys": n_unknown}
