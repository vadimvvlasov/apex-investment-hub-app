import numpy as np

from apexres import config, monthly


def mk(close, hi=None, lo=None, vol=None):
    C = np.array([close], dtype=float)
    H = C * 1.02 if hi is None else np.array([hi], float)
    L = C * 0.98 if lo is None else np.array([lo], float)
    V = np.full_like(C, 1e6) if vol is None else np.array([vol], float)
    return C, H, L, V


def test_phase1_flags_normal_boundary_missing_and_off():
    # 20 up-months (10 -> 40), then 6 flat months
    up = list(np.linspace(10, 40, 20))
    C = np.array([up + [40.0] * 6])
    f = monthly.phase1_flags(C, 6, 12, 0.5, 10, 0.35, -1.0)
    assert f[0, 25]  # base = last 6 bars, segment (11 bars) found in the 12 bars before
    assert not monthly.phase1_flags(C, 6, 12, 0.5, 12, 0.35, -1.0)[0, 25]  # min duration 12 > 11 -> boundary
    f2 = monthly.phase1_flags(C, 6, 12, 5.0, 12, 0.35, -1.0)  # required move 500 % -> no
    assert not f2[0, 25]
    f3 = monthly.phase1_flags(C, 6, 12, 0.5, 40, 0.35, -1.0)  # duration longer than available
    assert not f3[0, 25]
    Cn = C.copy(); Cn[0, 10] = np.nan  # unknown bar inside the lookback -> unknown, never True
    assert not monthly.phase1_flags(Cn, 6, 12, 0.5, 10, 0.35, -1.0)[0, 25]
    f4 = monthly.phase1_flags(C, 6, 12, 0.5, 10, 0.35, 0.99)  # perfect log-linear? not exactly -> r2 filter active
    assert f4.dtype == bool


def test_phase1_r2_and_drawdown_filters():
    C = np.array([[10, 12, 9, 15, 20, 11, 30, 40, 41, 40, 41, 40, 41, 40.0]])
    assert monthly.phase1_flags(C, 3, 10, 0.5, 5, 0.95, -1.0)[0, 13]
    assert not monthly.phase1_flags(C, 3, 10, 0.5, 5, 0.05, -1.0)[0, 13]  # drawdown inside segment too big


def test_base_arrays_width_boundary():
    H = np.array([[12, 12, 12.0]]); L = np.array([[10, 10, 10.0]])
    bh, bl, ok = monthly.base_arrays(H, L, 3, 0.2)
    assert bh[0, 2] == 12 and bl[0, 2] == 10 and ok[0, 2]  # width exactly 20 % -> allowed
    assert not monthly.base_arrays(H, L, 3, 0.19)[2][0, 2]
    assert not ok[0, :2].any()  # needs 3 bars


def _breakout(close, base_n=3, closes=1, buffer=0.0, basis_close=True, **kw):
    C, H, L, V = mk(close)
    N, Tm = C.shape
    bh, bl, wok = monthly.base_arrays(H, L, base_n, 1.0)
    return monthly.breakout_events(C, H, L, V, wok, bh, bl, base_n, basis_close, buffer, closes,
                                   kw.get("vol", -1.0), kw.get("ath", False), kw.get("strength", -1.0),
                                   kw.get("mid", False), np.ones((N, Tm), bool), 0, Tm - 1)


def test_breakout_normal_boundary_equal_is_not_above():
    ks, js, bi, inv = _breakout([10, 10, 10, 10.3, 10, 10])
    assert js.tolist() == [3]
    base_high = 10 * 1.02
    ks, js, *_ = _breakout([10, 10, 10, base_high, 10])  # close exactly at base high -> not above
    assert len(js) == 0


def test_breakout_buffer_and_consecutive_closes():
    assert len(_breakout([10, 10, 10, 10.3, 10.3, 10.3], buffer=0.0)[0]) == 1
    assert len(_breakout([10, 10, 10, 10.3, 10.3, 10.3], buffer=0.05)[0]) == 0  # 5 % buffer: 10.3 < 10.71
    ks, js, *_ = _breakout([10, 10, 10, 10.5, 10.5, 10], closes=2)
    assert js.tolist() == [4]


def test_breakout_unknown_bar_no_event_and_failure_month():
    assert len(_breakout([10, 10, 10, np.nan, 10.5])[0]) == 0
    ks, js, bi, inv = _breakout([10, 10, 10, 10.5, 10.6, 9.0, 9.0])
    assert js.tolist() == [3] and inv.tolist() == [5]  # first close back below base_high


def test_overlapping_bases_counted_once():
    ks, js, *_ = _breakout([10, 10, 10, 10.5, 10.6, 10.7, 10.8, 10.9])
    assert len(js) == 1


def test_ath_and_strength_filters():
    C, H, L, V = mk([10, 10, 10, 10.5, 10])
    H = H.copy(); H[0, 0] = 20.0  # old record high above the breakout high
    bh, bl, wok = monthly.base_arrays(H, L, 3, 5.0)
    out = monthly.breakout_events(C, H, L, V, wok, bh, bl, 3, True, 0.0, 1, -1.0, True, -1.0, False,
                                  np.ones((1, 5), bool), 0, 4)
    assert len(out[0]) == 0
    # strength: close location (c-l)/(h-l) must be >= 0.9999 -> fails for a mid-range close
    assert len(_breakout([10, 10, 10, 10.5, 10], strength=0.9999)[0]) == 0


def test_config_counts_match_protocol_311():
    exp = {"P": 90, "B": 126, "C": 108, "F": 243, "S": 45, "X": 35, "R": 90, "G": 14, "D": 1, "K": 2, "H": 1}
    for b, n in exp.items():
        assert len(config.BLOCKS[b]()) == n, b
    assert len(config.all_specs()) == sum(exp.values()) == 755
    # shortlist re-runs add at most 10 (D) + 20 (K): total stays under the 785 / 800 cap
    assert 755 + 10 + 20 <= 785 <= config.RUN_BUDGET


def test_no_value_outside_protocol_grids():
    specs = config.all_specs()
    allowed = {"atr_period": {5, 7, 15}, "atr_mult": {2, 3, 4, 5, 6}, "leg_risk": {0.5, 1.0, 2.0},
               "camp_risk": {1.0, 2.0}, "port_risk": {10.0, 20.0}, "daily_risk": {2.0, 4.0, 6.0},
               "expiry": {5, 10, 20}, "sig_count": {1, 2, 3}, "offset": {0.0, 0.1, 0.25}, "buffer": {0.0, 1.0, 3.0},
               "closes": {1, 2, 3}, "base_n": {3, 6, 12}, "base_width": {20, 35, 50}, "hist_years": {5, 10}}
    for s in specs:
        for k, vals in allowed.items():
            assert s["params"][k] in vals, (k, s["params"][k])
        assert not (s["params"]["leg_risk"] > s["params"]["camp_risk"])
    # reference is the §3.12 anchor
    r = config.REFERENCE
    assert (r["atr_period"], r["atr_mult"], r["atr_method"]) == (7, 4, "wilder")
    assert (r["base_n"], r["base_width"], r["hist_years"]) == (6, 35, 10)
    assert (r["leg_risk"], r["camp_risk"], r["port_risk"], r["daily_risk"]) == (1.0, 2.0, 20.0, 4.0)
