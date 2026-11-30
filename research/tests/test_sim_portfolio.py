import numpy as np
import pytest

from apexres import portfolio, sim


def bars(T=20, price=10.0):
    O = np.full(T, price); H = np.full(T, price + 0.5); L = np.full(T, price - 0.5); C = np.full(T, price)
    return O, H, L, C


def leg(O, H, L, C, entry=2, fill=10.0, mult=2.0, atr=1.0, **kw):
    T = len(C)
    a = np.full(T, atr)
    a[: kw.pop("atr_start", 0)] = np.nan
    p = dict(trail=False, trail_close=True, weekly=False, intraday=True, sma_k=0, donch_n=0, be_from=-1)
    p.update(kw)
    sma50 = kw.get("sma50", np.full(T, np.nan))
    path = np.full(T, np.nan, dtype=np.float32)
    wk = np.zeros(T, dtype=bool)
    wk[4::5] = True
    r = sim.sim_leg(O, H, L, C, a, sma50, np.full(T, np.nan), wk, entry, fill, mult, p["trail"], p["trail_close"],
                    p["weekly"], p["intraday"], p["sma_k"], p["donch_n"], p["be_from"], path)
    return r, path


def test_intraday_stop_normal_and_gap():
    O, H, L, C = bars()
    L[6] = 7.5
    (x, px, rs, init, *_), _ = leg(O, H, L, C)
    assert (x, px, rs, init) == (6, 8.0, 1, 8.0)
    O[6] = 7.0  # gap below the stop: filled at the open, not at the stop
    (x, px, rs, *_), _ = leg(O, H, L, C)
    assert (x, px, rs) == (6, 7.0, 1)


def test_stop_boundary_low_equal_stop_triggers():
    O, H, L, C = bars()
    L[5] = 8.0
    (x, px, rs, *_), _ = leg(O, H, L, C)
    assert (x, rs) == (5, 1)


def test_close_basis_exits_next_open_never_same_close():
    O, H, L, C = bars()
    C[6] = 7.9
    O[7] = 7.5
    (x, px, rs, *_), _ = leg(O, H, L, C, intraday=False)
    assert (x, px, rs) == (7, 7.5, 2)


def test_trailing_ratchets_up_only():
    O, H, L, C = bars(20)
    C[3:8] = [11, 12, 14, 13, 12.5]
    H[3:8] = C[3:8] + 0.2
    L[3:8] = C[3:8] - 0.2
    (x, px, rs, init, *_), path = leg(O, H, L, C, trail=True, trail_close=True)
    assert init == 8.0
    assert path[4] == pytest.approx(10.0)       # ref 12 - 2*1
    assert path[5] == pytest.approx(12.0)       # ref 14 - 2
    assert path[6] == pytest.approx(12.0) and path[7] == pytest.approx(12.0)  # never lowered
    assert np.all(np.diff(path[2:x][~np.isnan(path[2:x])]) >= -1e-9)


def test_weekly_cadence_updates_only_on_week_end():
    O, H, L, C = bars(20)
    C[3] = 14; H[3] = 14.2; L[3] = 13.8
    (x, *_), path = leg(O, H, L, C, trail=True, weekly=True)
    assert path[3] == pytest.approx(8.0)  # bar 3 is not a week end -> no update
    assert path[4] == pytest.approx(12.0)  # bar 4 is: ref 14 - 2


def test_atr_unknown_no_trade():
    O, H, L, C = bars()
    (x, *_), _ = leg(O, H, L, C, atr_start=5)
    assert x == -1


def test_end_of_data_marked_at_last_valid_close():
    O, H, L, C = bars()
    (x, px, rs, *_), _ = leg(O, H, L, C)
    assert (x, px, rs) == (19, 10.0, 5)


def test_sma_exit_consecutive_closes_and_unknown_never_exits():
    O, H, L, C = bars()
    sma = np.full(20, 10.0)
    C[5] = 9.0; C[6] = 9.0
    O[7] = 9.1
    (x, px, rs, *_), _ = leg(O, H, L, C, sma_k=2, sma50=sma)
    assert (x, px, rs) == (7, 9.1, 3)
    # same breach but the SMA is unknown -> no signal, no exit
    (x, px, rs, *_), _ = leg(O, H, L, C, sma_k=2, sma50=np.full(20, np.nan))
    assert rs == 5


def test_unknown_bar_gives_no_exit_signal():
    O, H, L, C = bars()
    for a in (O, H, L, C):
        a[6] = np.nan
    (x, px, rs, *_), _ = leg(O, H, L, C)
    assert rs == 5


# ---------------------------------------------------------------- portfolio
def replay(trades, cm=0.0, leg_risk=0.01, camp=0.02, port=0.2, daily=0.06, T=40):
    C = np.full((4, T), 100.0)
    paths = np.full((4, 2, T), np.nan, dtype=np.float32)
    for i, t in enumerate(trades):
        paths[t["tk"], t.get("leg", 0), t["ep"]: t["xp"] + 1] = t["st0"]
    a = lambda k, dt=float: np.array([t.get(k, 0) for t in trades], dtype=dt)
    return portfolio.replay(a("tk", np.int64), a("leg", np.int64), a("ep", np.int64), a("fill"), a("st0"),
                            a("xp", np.int64), a("xpx"), a("rsn", np.int64), a("camp", np.int64), paths, C, 1,
                            leg_risk, camp, port, daily, 0.01, cm, 100)


def trade(**o):
    d = dict(tk=0, leg=0, ep=3, fill=100.0, st0=90.0, xp=10, xpx=120.0, rsn=3, camp=0)
    d.update(o)
    return d


def test_sizing_floor_formula_and_pnl_gross():
    eq, heat, inv, nop, acc, sh, epx, xn, pnl, rsk, *_ = replay([trade()])
    assert acc[0] and sh[0] == 1000  # floor(10_000 / 10)
    assert pnl[0] == pytest.approx(1000 * 20.0)
    assert eq[-1] == pytest.approx(1_020_000)


def test_costs_reduce_pnl_and_sizing():
    g = replay([trade()], cm=0.0)
    n = replay([trade()], cm=1.0)
    assert n[8][0] < g[8][0] and n[5][0] <= g[5][0]
    # cost 2x is worse than 1x
    assert replay([trade()], cm=2.0)[8][0] < n[8][0]


def test_portfolio_cap_skips_second_trade_boundary():
    tr = [trade(tk=0), trade(tk=1)]
    ok = replay(tr, port=0.0201)  # two 1 % legs fit under 2.01 %
    assert ok[4].tolist() == [True, True]
    no = replay(tr, port=0.0199)
    assert no[4].tolist() == [True, False] and no[10] == 1


def test_daily_risk_cap():
    r = replay([trade(tk=0), trade(tk=1), trade(tk=2)], daily=0.025)
    assert r[4].sum() == 2


def test_no_leverage_reduces_shares_to_cash():
    r = replay([trade(st0=99.0)])  # 1 % risk / 1.0 distance would be 10_000 shares = 1e6 notional
    assert r[5][0] * 100.0 <= 1_000_000 + 1e-6 and r[4][0]


def test_addon_requires_open_campaign_and_campaign_budget():
    base = trade()
    add = trade(leg=1, ep=5, fill=110.0, st0=100.0, xp=10, xpx=120.0)
    r = replay([base, add], camp=0.02)
    assert r[4].tolist() == [True, True]
    r2 = replay([base, add], camp=0.0149)  # 1 % + 1 % add-on > cap -> add-on refused
    assert r2[4].tolist() == [True, False]
    r3 = replay([add])  # add-on without its first leg is never opened
    assert r3[4].tolist() == [False]


def test_same_day_exit_of_new_entry():
    r = replay([trade(ep=3, xp=3, xpx=95.0, rsn=1)])
    assert r[4][0] and r[8][0] < 0
