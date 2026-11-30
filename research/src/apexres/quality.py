"""Per-bar quality statuses and the per-snapshot data-quality report (protocol §7.3).

Statuses used here: valid, missing, stale, invalid. (`provisional` never occurs in a frozen snapshot;
`revised` is counted by comparing two fetches of the same build, see snapshot.revised_counts.)
Thresholds are protocol §7.3 values (APEX-PROPOSAL): stale >= 5 sessions, jump > 50 %, > 1 % non-valid
bars in the development period excludes an instrument.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

STALE_MIN_RUN = 5
JUMP = 0.5
EXCLUDE_SHARE = 0.01
VALID, MISSING, STALE, INVALID = "valid", "missing", "stale", "invalid"


def _stale_mask(o, h, l, c, v) -> np.ndarray:
    """Bars belonging to a run of >= 5 consecutive sessions with unchanged OHLC and zero volume."""
    same = np.zeros(len(c), dtype=bool)
    if len(c) > 1:
        same[1:] = (o[1:] == o[:-1]) & (h[1:] == h[:-1]) & (l[1:] == l[:-1]) & (c[1:] == c[:-1])
    flat = same & (v == 0)
    # a run of k flat bars (each unchanged vs previous) spans k+1 bars with unchanged OHLC
    out = np.zeros(len(c), dtype=bool)
    i = 0
    n = len(c)
    while i < n:
        if flat[i]:
            j = i
            while j + 1 < n and flat[j + 1]:
                j += 1
            run_bars = (j - i + 1) + 1  # include the first bar of the unchanged block
            if run_bars >= STALE_MIN_RUN:
                out[max(i - 1, 0): j + 1] = True
            i = j + 1
        else:
            i += 1
    return out


def classify(raw: pd.DataFrame, calendar: pd.DatetimeIndex) -> tuple[pd.DataFrame, dict]:
    """Return (frame on calendar grid with `status`, counts). raw has yfinance RAW_COLS, any order.

    Missing sessions are NaN rows with status `missing` (never interpolated).
    """
    counts = dict(rows=len(raw), duplicate=0, out_of_order=0, off_calendar=0, missing=0, stale=0, invalid=0,
                  suspect_jump=0, jump_explained_by_split=0, valid=0)
    idx = pd.DatetimeIndex(raw.index)
    counts["out_of_order"] = int((idx[1:] < idx[:-1]).sum()) if len(idx) > 1 else 0
    dup = idx.duplicated(keep="first")
    counts["duplicate"] = int(dup.sum())
    raw = raw[~dup].sort_index()
    in_cal = raw.index.isin(calendar)
    counts["off_calendar"] = int((~in_cal).sum())
    raw = raw[in_cal]
    first, last = raw.index.min(), calendar.max()
    grid = calendar[(calendar >= first) & (calendar <= last)]
    df = raw.reindex(grid)
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]
    present = df["close"].notna() | df["open"].notna() | df["high"].notna() | df["low"].notna()
    o, h, l, c, v = (df[k].to_numpy(float) for k in ("open", "high", "low", "close", "volume"))
    status = np.full(len(df), VALID, dtype=object)
    status[~present.to_numpy()] = MISSING
    with np.errstate(invalid="ignore"):
        bad = (
            (np.minimum.reduce([o, h, l, c]) <= 0) | (h < l) | (o > h) | (o < l) | (c > h) | (c < l) | (v < 0)
            | np.isnan(o) | np.isnan(h) | np.isnan(l) | np.isnan(c)
        )
        bad &= present.to_numpy()
        # suspect jump: |close/prev close - 1| > 50 %, not explained by a recorded split
        prev = np.r_[np.nan, c[:-1]]
        prev[np.r_[False, bad[:-1]]] = np.nan  # a bar after an invalid bar has no reliable reference
        jump = np.abs(c / prev - 1) > JUMP
    splits = df["stock_splits"].fillna(0).to_numpy(float)
    explained = (splits != 0) | np.r_[False, splits[:-1] != 0]
    counts["jump_explained_by_split"] = int((jump & explained).sum())
    jump_bad = jump & ~explained
    counts["suspect_jump"] = int(jump_bad.sum())
    inval = bad | jump_bad
    status[inval] = INVALID
    ok = status == VALID
    st = _stale_mask(np.nan_to_num(o), np.nan_to_num(h), np.nan_to_num(l), np.nan_to_num(c),
                     np.nan_to_num(v, nan=-1))
    status[st & ok] = STALE
    df["status"] = status
    for k in (MISSING, STALE, INVALID, VALID):
        counts[k] = int((status == k).sum())
    counts["sessions"] = len(df)
    return df, counts


def nonvalid_share(df: pd.DataFrame, start: str, end: str) -> float:
    w = df.loc[start:end]
    return float((w["status"] != VALID).mean()) if len(w) else 1.0


def exclusion(df: pd.DataFrame, dev_start="2000-01-01", dev_end="2017-12-31") -> tuple[bool, str]:
    """>1 % non-valid bars in the development period -> excluded (§7.3). No dev bars -> not excluded here
    (instrument simply has no development history; eligibility handles it)."""
    w = df.loc[dev_start:dev_end]
    if len(w) == 0:
        return False, "no development-period bars"
    share = float((w["status"] != VALID).mean())
    return share > EXCLUDE_SHARE, f"{share:.4f} non-valid in development period"
