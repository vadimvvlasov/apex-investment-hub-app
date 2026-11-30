"""Daily signals: eligibility (U0, §4.1), SMA checklist (M-007/M-008), breakout signal, bull-flag proxy
(§3.5), market regime (§3.9). All completed-bar only; NaN/unknown -> False."""
from __future__ import annotations

import numba as nb
import numpy as np
import pandas as pd

from .data import Bars, Panel, resample, to_daily
from .indicators import rmax, rmin, shift, sma

ADV_MIN = 1_000_000.0  # SC-046 text source; averaging window 50 bars = APEX-PROPOSAL (§4.1)
ADV_WINDOW = 50


def eligibility(p: Panel, hist_years: float) -> np.ndarray:
    """Point-in-time U0 eligibility: history >= hist_years since first bar; mean volume of last 50 bars
    > 1e6; close above Daily SMA200. Uses only data up to the date."""
    T = len(p.dates)
    adv = sma(p.V, ADV_WINDOW)
    s200 = sma(p.C, 200)
    with np.errstate(invalid="ignore"):
        liq = adv > ADV_MIN
        trend = p.C > s200
    first_dates = np.where(p.first_pos >= 0, p.first_pos, T - 1)
    fd = p.dates[first_dates].to_numpy()
    need = (p.dates.to_numpy()[None, :] - fd[:, None]) >= np.timedelta64(int(round(hist_years * 365.25)), "D")
    need &= (p.first_pos >= 0)[:, None]
    return liq & trend & need


def checklist(p: Panel, wk: Bars) -> np.ndarray:
    """M-007 weekly close > SMA50 and SMA200 (completed weekly bar); M-008 daily close > SMA20/50/200."""
    T = len(p.dates)
    w50, w200 = sma(wk.C, 50), sma(wk.C, 200)
    with np.errstate(invalid="ignore"):
        wok = (wk.C > w50) & (wk.C > w200)
    wok_d = to_daily(wk, wok.astype(float) + np.where(np.isnan(w200) | np.isnan(w50) | np.isnan(wk.C), np.nan, 0), T)
    d20, d50, d200 = sma(p.C, 20), sma(p.C, 50), sma(p.C, 200)
    with np.errstate(invalid="ignore"):
        dok = (p.C > d20) & (p.C > d50) & (p.C > d200)
    return (wok_d == 1.0) & dok


def breakout_signal(p: Panel) -> np.ndarray:
    """Daily close above the highest high of the prior 20 sessions (research proxy for a 'signal')."""
    ph = shift(rmax(p.H, 20))
    with np.errstate(invalid="ignore"):
        return p.C > ph


@nb.njit(cache=True)
def flag_breaks(H, L, C, V, pole_len, min_gain, max_retr, max_flag, vol_x, elig):
    """Bull-flag proxy. At bar t (close > pivot): pivot p = argmax High over the prior max_flag+1 bars
    (flag duration t-1-p in 1..max_flag); pole = pole_len bars up to p, gain = H[p]/min(L over pole) - 1;
    retracement = (H[p]-flag_low)/(H[p]-pole_low) <= max_retr; flag/pole mean volume <= vol_x (-1 = off).
    Returns bool (N, T) and the pivot level array (NaN where none)."""
    N, T = H.shape
    out = np.zeros((N, T), dtype=np.bool_)
    piv = np.full((N, T), np.nan)
    for k in range(N):
        for t in range(pole_len + max_flag + 2, T):
            if not elig[k, t] or np.isnan(C[k, t]):
                continue
            a = t - 1 - max_flag
            p, hp = -1, -np.inf
            bad = False
            for u in range(a, t):
                if np.isnan(H[k, u]) or np.isnan(L[k, u]):
                    bad = True
                    break
                if H[k, u] >= hp:
                    hp, p = H[k, u], u
            if bad or p < 0 or t - 1 - p < 1 or not (C[k, t] > hp):
                continue
            plo = np.inf
            for u in range(p - pole_len, p + 1):
                if np.isnan(L[k, u]):
                    bad = True
                    break
                if L[k, u] < plo:
                    plo = L[k, u]
            if bad or hp / plo - 1.0 < min_gain:
                continue
            flo = np.inf
            for u in range(p + 1, t):
                if L[k, u] < flo:
                    flo = L[k, u]
            if (hp - flo) / (hp - plo) > max_retr:
                continue
            if vol_x >= 0.0:
                fv, pv = 0.0, 0.0
                for u in range(p + 1, t):
                    fv += V[k, u]
                for u in range(p - pole_len, p + 1):
                    pv += V[k, u]
                if np.isnan(fv) or np.isnan(pv) or pv <= 0:
                    continue
                if (fv / (t - 1 - p)) / (pv / (pole_len + 1)) > vol_x:
                    continue
            out[k, t] = True
            piv[k, t] = hp
    return out, piv


def week_end_flags(p: Panel) -> np.ndarray:
    per = p.dates.to_period("W-FRI")
    last = np.r_[per[1:] != per[:-1], True]  # last session of each weekly period in the calendar
    return last


def regime_ok(p: Panel, method: str, breadth_x: float = 50.0) -> np.ndarray:
    """(T,) bool, True = new long entries allowed on the NEXT session (value computed at the close).
    Methods per protocol §3.9; 'none' -> all True."""
    T = len(p.dates)
    if method == "none":
        return np.ones(T, dtype=bool)
    spx = p.bench["SP500_PRICE"]
    sp = Panel(mode="split", dates=p.dates, tickers=["SPX"], O=spx[0:1], H=spx[1:2], L=spx[2:3], C=spx[3:4],
               V=np.zeros((1, T)), status=np.zeros((1, T), np.uint8), first_pos=np.array([0]), end_bound=p.end_bound)
    d200 = sma(sp.C, 200)[0]
    wk = resample(sp, "W")
    wk200 = to_daily(wk, sma(wk.C, 200), T)[0]
    wkc = to_daily(wk, wk.C, T)[0]
    with np.errstate(invalid="ignore"):
        if method == "wk200":
            return wkc > wk200
        if method == "d200":
            return sp.C[0] > d200
        if method == "breadth":
            s200 = sma(p.C, 200)
            with np.errstate(invalid="ignore", divide="ignore"):
                above = (p.C > s200)
                have = ~np.isnan(s200) & ~np.isnan(p.C)
                share = 100.0 * (above & have).sum(0) / np.maximum(have.sum(0), 1)
            return share >= breadth_x  # bull; <= 100-x bear; between = sideways -> also blocked
        if method == "tf3":
            mo = resample(sp, "M")
            m200 = to_daily(mo, sma(mo.C, 200), T)[0]
            mc = to_daily(mo, mo.C, T)[0]
            bear = (mc < m200) & (wkc < wk200) & (sp.C[0] < d200)
            return ~bear
    raise ValueError(method)


def pyhl_gate(p: Panel, mo: Bars) -> np.ndarray:
    """(N, T) bool: bullish prior-year-high bias = latest completed Monthly close above the previous
    calendar year's high (SC-091; calendar-year reading = APEX-PROPOSAL, DX-26). Unknown -> False."""
    T = len(p.dates)
    yrs = np.array([pr.year for pr in mo.periods])
    pyh = np.full(mo.H.shape, np.nan)
    for y in np.unique(yrs):
        prev = yrs == (y - 1)
        if prev.sum() == 12:
            hh = mo.H[:, prev]
            pyh[:, yrs == y] = np.max(hh, axis=1)[:, None]  # NaN propagates if any month unknown
    with np.errstate(invalid="ignore"):
        bull = (mo.C > pyh).astype(float)
    bull[np.isnan(pyh) | np.isnan(mo.C)] = np.nan
    return to_daily(mo, bull, T) == 1.0
