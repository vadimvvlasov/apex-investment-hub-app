"""Monthly-level research proxies: Phase 1 / Phase 2 / Phase 3 event detection (protocol §3.1-§3.3).

Everything here is APEX-PROPOSAL (research proxy): it defines nothing in the product. Operates on
completed Monthly bars only, ticker-major arrays (N, Tm). NaN = unknown, never passes.
"""
from __future__ import annotations

import numba as nb
import numpy as np

from .indicators import rmax, rmin


@nb.njit(cache=True)
def phase1_flags(Cm, n_base, hist_bars, move, dur, dd, r2_min):
    """flag[k, i] True if a base of n_base bars ending at month i is preceded by a qualifying Phase 1 segment.

    Segment: lowest close in the `hist_bars` before the base start, to the highest close after it and
    before the base. move: fraction; dur: bars; dd: max drawdown fraction; r2_min < 0 means `off`."""
    N, Tm = Cm.shape
    out = np.zeros((N, Tm), dtype=np.bool_)
    for k in range(N):
        for i in range(n_base - 1, Tm):
            s = i - n_base + 1
            w0 = s - hist_bars
            if w0 < 0:
                continue
            ok = True
            for t in range(w0, s):
                if np.isnan(Cm[k, t]):
                    ok = False
                    break
            if not ok:
                continue
            lo = w0
            for t in range(w0, s - 1):
                if Cm[k, t] < Cm[k, lo]:
                    lo = t
            if lo >= s - 1:
                continue
            hi = lo + 1
            for t in range(lo + 1, s):
                if Cm[k, t] > Cm[k, hi]:
                    hi = t
            if Cm[k, hi] / Cm[k, lo] - 1.0 < move or hi - lo < dur:
                continue
            peak, mdd = Cm[k, lo], 0.0
            for t in range(lo, hi + 1):
                if Cm[k, t] > peak:
                    peak = Cm[k, t]
                d = (peak - Cm[k, t]) / peak
                if d > mdd:
                    mdd = d
            if mdd > dd:
                continue
            if r2_min >= 0.0:
                m = hi - lo + 1
                sx = sy = sxx = sxy = syy = 0.0
                for j in range(m):
                    y = np.log(Cm[k, lo + j])
                    sx += j
                    sy += y
                    sxx += j * j
                    sxy += j * y
                    syy += y * y
                den = (m * sxx - sx * sx) * (m * syy - sy * sy)
                r2 = (m * sxy - sx * sy) ** 2 / den if den > 0 else 0.0
                if r2 < r2_min:
                    continue
            out[k, i] = True
    return out


def base_arrays(Hm, Lm, n_base, width):
    """base_high / base_low over the n_base completed bars ending at each month; width_ok."""
    bh, bl = rmax(Hm, n_base), rmin(Lm, n_base)
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = (bh / bl - 1.0) <= width
    return bh, bl, ok & ~np.isnan(bh) & ~np.isnan(bl)


@nb.njit(cache=True)
def base_events(base_ok, n_base, elig_m, first_dec, last_dec):
    """P1 x P2 event: the first month a qualifying base is complete; bases overlapping a kept one are
    skipped (protocol §4.4 item 4). Returns (ticker, month i) arrays."""
    N, Tm = base_ok.shape
    ks = [np.int64(0) for _ in range(0)]
    js = [np.int64(0) for _ in range(0)]
    for k in range(N):
        pe = -1
        for i in range(Tm):
            if not base_ok[k, i]:
                continue
            s = i - n_base + 1
            if s <= pe:
                continue
            pe = i
            if elig_m[k, i] and first_dec <= i <= last_dec:
                ks.append(k)
                js.append(i)
    return np.array(ks, dtype=np.int64), np.array(js, dtype=np.int64)


@nb.njit(cache=True)
def breakout_events(Cm, Hm, Lm, Vm, base_ok, BH, BL, n_base, basis_close, buffer, closes, vol_mult,
                    ath, strength, inval_mid, elig_m, first_dec, last_dec):
    """Phase 3 events. Base ends at month i = j - closes; months i+1..j all above BH[i]*(1+buffer) on the
    chosen basis; filters at confirming bar j. Returns arrays: ticker, j, base_end i, invalidation month
    (-1 if none inside the data). Overlapping bases counted once (first event). Decision = end of month j."""
    N, Tm = Cm.shape
    ks = [np.int64(0) for _ in range(0)]
    js = [np.int64(0) for _ in range(0)]
    bi = [np.int64(0) for _ in range(0)]
    inv = [np.int64(0) for _ in range(0)]
    for k in range(N):
        pe = -1
        runmax = np.full(Tm, np.nan)
        m = -np.inf
        for t in range(Tm):
            runmax[t] = m
            if not np.isnan(Hm[k, t]) and Hm[k, t] > m:
                m = Hm[k, t]
        for j in range(Tm):
            i = j - closes
            if i < n_base - 1 or not base_ok[k, i]:
                continue
            s = i - n_base + 1
            if s <= pe:
                continue
            lvl = BH[k, i] * (1.0 + buffer)
            good = True
            for t in range(i + 1, j + 1):
                v = Cm[k, t] if basis_close else Hm[k, t]
                if np.isnan(v) or not (v > lvl):
                    good = False
                    break
            if not good:
                continue
            if strength >= 0.0:
                rng = Hm[k, j] - Lm[k, j]
                if np.isnan(rng) or rng <= 0 or (Cm[k, j] - Lm[k, j]) / rng < strength:
                    continue
            if vol_mult >= 0.0:
                if j < 6:
                    continue
                sv, okv = 0.0, True
                for t in range(j - 6, j):
                    if np.isnan(Vm[k, t]):
                        okv = False
                        break
                    sv += Vm[k, t]
                if not okv or sv <= 0 or np.isnan(Vm[k, j]) or Vm[k, j] / (sv / 6.0) < vol_mult:
                    continue
            if ath:
                if np.isnan(Hm[k, j]) or not (Hm[k, j] > runmax[j]):
                    continue
            pe = i
            if elig_m[k, j] and first_dec <= j <= last_dec:
                level = (BH[k, i] + BL[k, i]) / 2.0 if inval_mid else BH[k, i]
                kk = -1
                for t in range(j + 1, Tm):
                    if not np.isnan(Cm[k, t]) and Cm[k, t] < level:
                        kk = t
                        break
                ks.append(k)
                js.append(j)
                bi.append(i)
                inv.append(kk)
    return (np.array(ks, dtype=np.int64), np.array(js, dtype=np.int64), np.array(bi, dtype=np.int64),
            np.array(inv, dtype=np.int64))


@nb.njit(cache=True)
def outcomes(Od, Hd, Ld, Cd, bO, bC, ks, dec_pos, horizons_bars):
    """Forward outcomes from the next tradable price (open of the session after the decision date).
    horizons_bars are daily-bar counts (daily blocks) per column. Returns ret, excess, mfe, mae (E, nh)
    NaN where the horizon runs past the data or any needed price is unknown."""
    E, nh = len(ks), horizons_bars.shape[1]
    ret = np.full((E, nh), np.nan)
    exc = np.full((E, nh), np.nan)
    mfe = np.full((E, nh), np.nan)
    mae = np.full((E, nh), np.nan)
    T = Od.shape[1]
    for e in range(E):
        k, ep = ks[e], dec_pos[e] + 1
        if ep >= T:
            continue
        p0 = Od[k, ep]
        b0 = bO[ep]
        if np.isnan(p0) or np.isnan(b0):
            continue
        for h in range(nh):
            xp = ep + horizons_bars[e, h] - 1
            if xp >= T:
                continue
            c1, b1 = Cd[k, xp], bC[xp]
            if np.isnan(c1) or np.isnan(b1):
                continue
            hi, lo = -np.inf, np.inf
            for t in range(ep, xp + 1):
                if not np.isnan(Hd[k, t]) and Hd[k, t] > hi:
                    hi = Hd[k, t]
                if not np.isnan(Ld[k, t]) and Ld[k, t] < lo:
                    lo = Ld[k, t]
            r = c1 / p0 - 1.0
            ret[e, h] = r
            exc[e, h] = r - (b1 / b0 - 1.0)
            mfe[e, h] = hi / p0 - 1.0
            mae[e, h] = lo / p0 - 1.0
    return ret, exc, mfe, mae
