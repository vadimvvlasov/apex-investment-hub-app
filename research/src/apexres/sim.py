"""Per-ticker setup -> entry -> exit simulation (numba, parallel over tickers).

Point-in-time: a decision at the close of bar t acts no earlier than the next bar (open or stop trigger);
nothing at bar t uses data after t. Unknown (NaN) bars never trigger anything. Costs are NOT applied here
(prices are raw model fills); the portfolio layer applies cost model cm-0.1.
Exit reasons: 1 stop (intraday), 2 close-below-stop (next open), 3 SMA50 breach, 4 Donchian, 5 end of data.
"""
from __future__ import annotations

import numba as nb
import numpy as np

MAXE = 64  # max breakout events per ticker in the development period (overflow raises)
MAXTR = 2 * MAXE


@nb.njit(cache=True)
def sim_leg(O, H, L, C, atr, sma50, dlow, wkend, entry_pos, fill, mult, trail, trail_close, weekly,
            intraday, sma_k, donch_n, be_from, stop_path):
    """Walk one leg forward. Returns (exit_pos, exit_px, reason, init_stop, mae_R, mfe_R); exit_pos = -1
    if the leg cannot be opened (ATR unknown). stop_path[u] = stop in force after bar u's update."""
    T = len(C)
    nan = np.nan
    if entry_pos < 1 or entry_pos >= T:
        return -1, nan, 0, nan, nan, nan
    a0 = atr[entry_pos - 1]
    if np.isnan(a0) or np.isnan(fill):
        return -1, nan, 0, nan, nan, nan
    init = fill - mult * a0
    if init <= 0.0:
        return -1, nan, 0, nan, nan, nan
    stop, ref = init, fill
    risk = fill - init
    below, dbreak = 0, 0
    mn, mx = np.inf, -np.inf
    last_valid = -1
    for u in range(entry_pos, T):
        if not np.isnan(L[u]):
            if L[u] < mn:
                mn = L[u]
            if H[u] > mx:
                mx = H[u]
            if intraday and L[u] <= stop:
                px = stop if u == entry_pos else min(stop, O[u])
                stop_path[u] = stop
                return u, px, 1, init, (fill - mn) / risk, (mx - fill) / risk
        stop_path[u] = stop
        if np.isnan(C[u]):
            continue
        last_valid = u
        flag = 0
        if (not intraday) and C[u] < stop:
            flag = 2
        if sma_k > 0:
            if (not np.isnan(sma50[u])) and C[u] < sma50[u]:
                below += 1
            else:
                below = 0
            if below >= sma_k:
                flag = 3
        if donch_n > 0:
            if (not np.isnan(dlow[u])) and C[u] < dlow[u]:
                dbreak += 1
            else:
                dbreak = 0
            if dbreak >= donch_n:
                flag = 4
        if flag > 0:
            v = u + 1
            while v < T and np.isnan(O[v]):
                v += 1
            if v >= T:
                return u, C[u], 5, init, (fill - mn) / risk, (mx - fill) / risk
            return v, O[v], flag, init, (fill - mn) / risk, (mx - fill) / risk
        if trail:
            r = C[u] if trail_close else H[u]
            if r > ref:
                ref = r
            if (not weekly) or wkend[u]:
                if not np.isnan(atr[u]):
                    ns = ref - mult * atr[u]
                    if ns > stop:
                        stop = ns
        if be_from >= 0 and u >= be_from and fill > stop:
            stop = fill
        stop_path[u] = stop
    if last_valid < 0:
        return -1, nan, 0, nan, nan, nan
    return last_valid, C[last_valid], 5, init, (fill - mn) / risk, (mx - fill) / risk


@nb.njit(parallel=True, cache=True)
def simulate_all(O, H, L, C, elig, chk, sig, flagbrk, gate, atr, sma50, dlow, wkend, brk_pos, inval_pos,
                 sig_count, offset, fill_model, expiry, def_a, mult, trail, trail_close, weekly, intraday,
                 sma_k, donch_n, addon):
    N, T = C.shape
    E = brk_pos.shape[1]
    leg = np.full((N, MAXTR), -1, dtype=np.int8)
    ep = np.full((N, MAXTR), -1, dtype=np.int64)
    fillp = np.full((N, MAXTR), np.nan)
    st0 = np.full((N, MAXTR), np.nan)
    xp = np.full((N, MAXTR), -1, dtype=np.int64)
    xpx = np.full((N, MAXTR), np.nan)
    rsn = np.zeros((N, MAXTR), dtype=np.int8)
    mae = np.full((N, MAXTR), np.nan)
    mfe = np.full((N, MAXTR), np.nan)
    camp = np.full((N, MAXTR), -1, dtype=np.int64)
    sb = np.full((N, MAXTR), -1, dtype=np.int64)  # decision (signal) bar that created the entry
    paths = np.full((N, 2, T), np.nan, dtype=np.float32)
    ntr = np.zeros(N, dtype=np.int64)
    for k in nb.prange(N):
        busy = -1
        m = 0
        for e in range(E):
            b = brk_pos[k, e]
            if b < 0:
                break
            end = min(inval_pos[k, e] - 1, T - 1)  # signals stop at the bar before the invalidating close
            cnt = 0
            flag_seen = False
            t = b + 1
            e_pos, e_fill = -1, np.nan
            sbar = -1
            while t <= end:
                if flagbrk[k, t]:
                    flag_seen = True
                if elig[k, t] and chk[k, t] and sig[k, t] and (flag_seen or not def_a):
                    cnt += 1
                    if cnt >= sig_count:
                        trig = H[k, t] + offset * (H[k, t] - L[k, t])
                        sbar = t
                        last = min(t + expiry, end)
                        for u in range(t + 1, last + 1):
                            if np.isnan(C[k, u]):
                                continue
                            if fill_model == 0:
                                if H[k, u] >= trig and gate[k, u - 1]:
                                    e_pos, e_fill = u, max(trig, O[k, u])
                                    break
                            else:
                                if C[k, u] > trig and u + 1 < T and gate[k, u] and not np.isnan(O[k, u + 1]):
                                    e_pos, e_fill = u + 1, O[k, u + 1]
                                    break
                        break
                t += 1
            if e_pos < 0 or e_pos <= busy or m + 2 > MAXTR:
                continue
            cid = k * E + e
            x1, px1, r1, s1, ma1, mf1 = sim_leg(O[k], H[k], L[k], C[k], atr[k], sma50[k], dlow[k], wkend, e_pos,
                                                e_fill, mult, trail, trail_close, weekly, intraday, sma_k,
                                                donch_n, -1, paths[k, 0])
            if x1 < 0:
                continue
            leg2 = False
            x2, px2, r2, s2, ma2, mf2 = -1, np.nan, 0, np.nan, np.nan, np.nan
            if addon > 0:
                R = e_fill - s1
                p = -1
                for u in range(e_pos + 1, x1):
                    if np.isnan(C[k, u]):
                        continue
                    if addon == 1 and H[k, u] >= e_fill + R and gate[k, u - 1]:
                        p = u
                        break
                    if addon == 2 and flagbrk[k, u] and gate[k, u] and u + 1 < x1:
                        p = u
                        break
                if p >= 0:
                    if addon == 1:
                        l2_pos, l2_fill = p, max(e_fill + R, O[k, p])
                    else:
                        l2_pos, l2_fill = p + 1, O[k, p + 1]
                    paths[k, 0, e_pos:] = np.nan
                    x1b, px1b, r1b, s1b, ma1b, mf1b = sim_leg(
                        O[k], H[k], L[k], C[k], atr[k], sma50[k], dlow[k], wkend, e_pos, e_fill, mult, trail,
                        trail_close, weekly, intraday, sma_k, donch_n, p, paths[k, 0])
                    if x1b > l2_pos and not np.isnan(l2_fill):
                        x2, px2, r2, s2, ma2, mf2 = sim_leg(
                            O[k], H[k], L[k], C[k], atr[k], sma50[k], dlow[k], wkend, l2_pos, l2_fill, mult,
                            trail, trail_close, weekly, intraday, sma_k, donch_n, -1, paths[k, 1])
                        if x2 >= 0:
                            x1, px1, r1, ma1, mf1 = x1b, px1b, r1b, ma1b, mf1b
                            leg2 = True
                    if not leg2:  # add-on rejected: restore the plain leg-1 path
                        paths[k, 0, e_pos:] = np.nan
                        x1, px1, r1, s1, ma1, mf1 = sim_leg(
                            O[k], H[k], L[k], C[k], atr[k], sma50[k], dlow[k], wkend, e_pos, e_fill, mult, trail,
                            trail_close, weekly, intraday, sma_k, donch_n, -1, paths[k, 0])
            leg[k, m], ep[k, m], fillp[k, m], st0[k, m] = 0, e_pos, e_fill, s1
            xp[k, m], xpx[k, m], rsn[k, m], mae[k, m], mfe[k, m], camp[k, m] = x1, px1, r1, ma1, mf1, cid
            sb[k, m] = sbar
            m += 1
            busy = x1
            if leg2:
                leg[k, m], ep[k, m], fillp[k, m], st0[k, m] = 1, l2_pos, l2_fill, s2
                xp[k, m], xpx[k, m], rsn[k, m], mae[k, m], mfe[k, m], camp[k, m] = x2, px2, r2, ma2, mf2, cid
                sb[k, m] = p
                m += 1
                busy = max(busy, x2)
        ntr[k] = m
    return leg, ep, fillp, st0, xp, xpx, rsn, mae, mfe, camp, sb, paths, ntr
