"""Event-driven portfolio replay with fixed-fractional risk sizing (`00` §9.2) and cost model cm-0.1 (§5.5).

Risk definitions (APEX-PROPOSAL research readings, stated in every report):
  * leg risk $ = shares * (entry price incl. costs - initial stop)
  * open risk  = sum over open legs of shares * max(entry price incl. costs - stop in force, 0)
  * campaign cap counts the allocated leg risk budgets (initial leg + add-on legs)
  * no leverage: total invested <= equity (cash never negative)
"""
from __future__ import annotations

import numba as nb
import numpy as np

COMMISSION = 0.0005  # 0.05 % per side
HALF_SPREAD = 0.0005  # 5 bps per side
ENTRY_SLIP = 0.0010  # 10 bps
STOP_SLIP = 0.0010  # 10 bps further on stop exits
EQUITY0 = 1_000_000.0


@nb.njit(cache=True)
def replay(tk, leg, ep, fill, st0, xp, xpx, rsn, camp, paths, C, t0, leg_risk, camp_cap, port_cap, daily_cap,
           addon_risk, cm, n_camp, nocash=False):
    """Trades must be sorted by (ep, tk, leg). Returns equity, heat, invested, n_open per day (from t0) and
    per-trade outputs (accepted, shares, entry_px, exit_px, pnl, risk$)."""
    M = len(tk)
    T = C.shape[1]
    eq = np.full(T, np.nan)
    heat = np.zeros(T)
    inv = np.zeros(T)
    nopen = np.zeros(T)
    acc = np.zeros(M, dtype=np.bool_)
    shares = np.zeros(M)
    epx = np.full(M, np.nan)
    xnet = np.full(M, np.nan)
    pnl = np.zeros(M)
    rsk = np.zeros(M)
    skip_caps = 0
    skip_cash = 0
    status = np.zeros(M, dtype=np.int8)  # diagnostics: 1 accepted, 2 skipped cash, 3 skipped caps (campaign / portfolio), 4 other, 5 skipped daily cap (A0.6g)
    camp_alloc = np.zeros(n_camp)
    camp_open = np.zeros(n_camp, dtype=np.bool_)
    openl = np.empty(M, dtype=np.int64)
    nop = 0
    lastc = np.full(M, np.nan)
    cash = EQUITY0
    i = 0
    while i < M and ep[i] < t0:
        i += 1
    eq_prev = EQUITY0
    for t in range(t0, T):
        # state at end of t-1
        orisk = 0.0
        for q in range(nop):
            j = openl[q]
            s = paths[tk[j], leg[j], t - 1]
            if np.isnan(s):
                s = st0[j]
            r = shares[j] * (epx[j] - s)
            if r > 0:
                orisk += r
        newrisk = 0.0
        while i < M and ep[i] == t:
            j = i
            i += 1
            if leg[j] == 1 and not camp_open[camp[j] % n_camp]:
                status[j] = 4
                continue
            tgt = (leg_risk if leg[j] == 0 else addon_risk) * eq_prev
            epc = fill[j] * (1.0 + cm * (HALF_SPREAD + ENTRY_SLIP))
            dist = epc - st0[j]
            if dist <= 0:
                status[j] = 4
                continue
            n = np.floor(tgt / dist)
            cps = camp[j] % n_camp
            if leg[j] == 1 and camp_alloc[cps] + addon_risk > camp_cap + 1e-12:
                skip_caps += 1
                status[j] = 3
                continue
            if n < 1:
                status[j] = 4
                continue
            risk = n * dist
            if orisk + newrisk + risk > port_cap * eq_prev:
                skip_caps += 1
                status[j] = 3
                continue
            if newrisk + risk > daily_cap * eq_prev:
                skip_caps += 1
                status[j] = 5  # A0.6g: daily new-risk cap (portfolio cap is checked first); same skip count as before
                continue
            cost = n * epc * (1.0 + cm * COMMISSION)
            if cost > cash and not nocash:
                n = np.floor(cash / (epc * (1.0 + cm * COMMISSION)))
                if n < 1:
                    skip_cash += 1
                    status[j] = 2
                    continue
                cost = n * epc * (1.0 + cm * COMMISSION)
                risk = n * dist
            cash -= cost
            acc[j], shares[j], epx[j], rsk[j] = True, n, epc, risk
            status[j] = 1
            newrisk += risk
            camp_alloc[cps] += leg_risk if leg[j] == 0 else addon_risk
            camp_open[cps] = True
            openl[nop] = j
            nop += 1
        q = 0
        while q < nop:
            j = openl[q]
            if xp[j] == t:
                slip = STOP_SLIP if (rsn[j] == 1 or rsn[j] == 2) else 0.0
                px = xpx[j] * (1.0 - cm * (HALF_SPREAD + slip))
                proceeds = shares[j] * px * (1.0 - cm * COMMISSION)
                cash += proceeds
                xnet[j] = px
                pnl[j] = proceeds - shares[j] * epx[j] * (1.0 + cm * COMMISSION)
                nop -= 1
                openl[q] = openl[nop]
            else:
                q += 1
        mv, h, nn = 0.0, 0.0, 0
        for q in range(nop):
            j = openl[q]
            c = C[tk[j], t]
            if not np.isnan(c):
                lastc[j] = c
            lc = lastc[j] if not np.isnan(lastc[j]) else epx[j]
            mv += shares[j] * lc
            s = paths[tk[j], leg[j], t]
            if np.isnan(s):
                s = st0[j]
            r = shares[j] * (epx[j] - s)
            if r > 0:
                h += r
            nn += 1
        eq[t] = cash + mv
        eq_prev = eq[t]
        heat[t] = h / eq[t]
        inv[t] = mv / eq[t]
        nopen[t] = nn
    return eq, heat, inv, nopen, acc, shares, epx, xnet, pnl, rsk, skip_caps, skip_cash, status
