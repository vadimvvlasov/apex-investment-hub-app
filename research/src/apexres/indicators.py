"""NaN-aware indicators. SMA(N) is NaN (null) before N valid bars; a window containing any unknown bar
is unknown. ATR method is explicit (protocol §3.6, `02` §5). Arrays are ticker-major (N, T)."""
from __future__ import annotations

import numba as nb
import numpy as np
import pandas as pd


def sma(x: np.ndarray, n: int) -> np.ndarray:
    ok = ~np.isnan(x)
    cs = np.cumsum(np.where(ok, x, 0.0), axis=1)
    cc = np.cumsum(ok, axis=1)
    out = np.full(x.shape, np.nan)
    if x.shape[1] < n:
        return out
    s = cs[:, n - 1:].copy()
    s[:, 1:] -= cs[:, : -n]
    c = cc[:, n - 1:].copy()
    c[:, 1:] -= cc[:, : -n]
    res = np.where(c == n, s / n, np.nan)
    out[:, n - 1:] = res
    return out


def _roll(x: np.ndarray, n: int, how: str) -> np.ndarray:
    r = pd.DataFrame(x.T).rolling(n, min_periods=n)
    return getattr(r, how)().to_numpy().T


def rmax(x, n):
    return _roll(x, n, "max")


def rmin(x, n):
    return _roll(x, n, "min")


def shift(x: np.ndarray, k: int = 1) -> np.ndarray:
    out = np.full(x.shape, np.nan)
    out[:, k:] = x[:, :-k]
    return out


def true_range(H, L, C):
    pc = shift(C)
    return np.maximum(H - L, np.maximum(np.abs(H - pc), np.abs(L - pc)))  # NaN propagates


@nb.njit(cache=True)
def _wilder(tr, n):
    N, T = tr.shape
    out = np.full((N, T), np.nan)
    for k in range(N):
        cnt, s, prev = 0, 0.0, np.nan
        for t in range(T):
            v = tr[k, t]
            if np.isnan(v):
                cnt, s, prev = 0, 0.0, np.nan
                continue
            if cnt < n:
                cnt += 1
                s += v
                if cnt == n:
                    prev = s / n
                    out[k, t] = prev
            else:
                prev = (prev * (n - 1) + v) / n
                out[k, t] = prev
    return out


def atr(H, L, C, n: int, method: str) -> np.ndarray:
    tr = true_range(H, L, C)
    if method == "wilder":
        return _wilder(tr, n)
    if method == "simple":
        return sma(tr, n)
    raise ValueError(method)
