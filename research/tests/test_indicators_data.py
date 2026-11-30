import numpy as np
import pandas as pd
import pytest

from apexres import indicators as ind
from apexres.data import MixedModeError, load_panel, panel_from_frames, resample, to_daily


def test_sma_normal_hand_calculated():
    x = np.array([[1, 2, 3, 4, 5, 6.0]])
    out = ind.sma(x, 3)
    assert np.isnan(out[0, :2]).all()
    assert out[0, 2:].tolist() == pytest.approx([2, 3, 4, 5])


def test_sma_null_before_n_valid_bars_boundary():
    x = np.arange(1, 201, dtype=float)[None, :]
    out = ind.sma(x, 200)
    assert np.isnan(out[0, :199]).all()  # 199 bars: still null (no shortened SMA)
    assert out[0, 199] == pytest.approx(100.5)


def test_sma_unknown_bar_makes_window_unknown_missing():
    x = np.arange(1, 11, dtype=float)[None, :].copy()
    x[0, 4] = np.nan
    out = ind.sma(x, 3)
    assert np.isnan(out[0, 4:7]).all() and not np.isnan(out[0, 7])


def test_atr_wilder_hand_calculated_and_simple():
    H = np.array([[11, 12, 13, 14, 15.0]])
    L = np.array([[9, 10, 11, 12, 13.0]])
    C = np.array([[10, 11, 12, 13, 14.0]])
    # TR[1:] = max(H-L, |H-pc|, |L-pc|) = 2 each (bar 0 has no prev close -> NaN)
    w = ind.atr(H, L, C, 2, "wilder")
    assert np.isnan(w[0, :2]).all()
    assert w[0, 2:].tolist() == pytest.approx([2, 2, 2])
    s = ind.atr(H, L, C, 2, "simple")
    assert s[0, 2:].tolist() == pytest.approx([2, 2, 2])
    with pytest.raises(ValueError):
        ind.atr(H, L, C, 2, "ema")


def test_atr_wilder_recursion_value():
    H = np.array([[0, 12, 14, 18.0]]); L = np.array([[0, 10, 11, 12.0]]); C = np.array([[10, 11, 13, 17.0]])
    tr = ind.true_range(H, L, C)
    assert tr[0, 1:].tolist() == pytest.approx([2, 3, 6])
    w = ind.atr(H, L, C, 2, "wilder")
    assert w[0, 2] == pytest.approx(2.5) and w[0, 3] == pytest.approx((2.5 * 1 + 6) / 2)


def test_atr_unknown_resets_wilder():
    H = np.full((1, 8), 12.0); L = np.full((1, 8), 10.0); C = np.full((1, 8), 11.0)
    H[0, 4] = np.nan; L[0, 4] = np.nan; C[0, 4] = np.nan
    a = ind.atr(H, L, C, 2, "wilder")
    assert not np.isnan(a[0, 3]) and np.isnan(a[0, 4:7]).all()


def _frame(dates, mode_close=10.0, bad_at=None):
    df = pd.DataFrame({"open": mode_close, "high": mode_close + 1, "low": mode_close - 1, "close": mode_close,
                       "volume": 1e6, "status": "valid"}, index=dates)
    if bad_at is not None:
        df.iloc[bad_at, df.columns.get_loc("status")] = "invalid"
    return df


def test_mixed_adjustment_modes_fail():
    d = pd.bdate_range("2020-01-01", periods=10)
    with pytest.raises(MixedModeError):
        panel_from_frames({"A": ("split", _frame(d)), "B": ("split+dividend", _frame(d))}, d)


def test_non_valid_bar_becomes_unknown_and_resample_excludes_partial():
    d = pd.bdate_range("2020-01-01", "2020-03-18")
    p = panel_from_frames({"A": ("split", _frame(d, bad_at=5))}, d)
    assert np.isnan(p.C[0, 5]) and not np.isnan(p.C[0, 4])
    mo = resample(p, "M")
    # Jan contains the invalid bar -> unknown monthly bar; March is partial (as_of = last date) -> dropped
    assert len(mo.end_pos) == 2 and np.isnan(mo.C[0, 0]) and not np.isnan(mo.C[0, 1])
    wk = resample(p, "W")
    assert wk.end_dates[-1] <= d[-1]


def test_to_daily_visible_only_after_bar_completes():
    d = pd.bdate_range("2020-01-01", "2020-03-31")
    p = panel_from_frames({"A": ("split", _frame(d))}, d)
    mo = resample(p, "M")
    x = to_daily(mo, np.arange(len(mo.end_pos), dtype=float)[None, :] + 1, len(d))[0]
    jan_end = mo.end_pos[0]
    assert np.isnan(x[jan_end - 1]) and x[jan_end] == 1.0


def test_holdout_closed(syn_snapshot):
    with pytest.raises(PermissionError):
        load_panel(syn_snapshot, "split", end=pd.Timestamp("2018-03-01"))
