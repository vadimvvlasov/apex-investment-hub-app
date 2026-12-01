"""Load a frozen snapshot into a single-adjustment-mode panel (ticker-major arrays, NaN = unknown).

A bar whose status is not `valid` becomes NaN in every field, so every dependent indicator is `unknown`
(NaN) and `unknown` never produces a signal (NaN compares False). Weekly / Monthly bars are built from
Daily and are NaN if any session inside them is NaN. Nothing is interpolated or filled.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from . import LABEL
from .snapshot import verify

MODES = ("split", "split+dividend")
PRE, VALID, MISSING, STALE, INVALID = 4, 0, 1, 2, 3
_ST = {"valid": VALID, "missing": MISSING, "stale": STALE, "invalid": INVALID}
DEV_START, DEV_END = pd.Timestamp("2000-01-01"), pd.Timestamp("2017-12-31")
PANEL_START = pd.Timestamp("1980-01-01")


class MixedModeError(RuntimeError):
    """A run found inputs of more than one adjustment mode (protocol §6.1)."""


@dataclass
class Panel:
    mode: str
    dates: pd.DatetimeIndex
    tickers: list[str]
    O: np.ndarray
    H: np.ndarray
    L: np.ndarray
    C: np.ndarray
    V: np.ndarray
    status: np.ndarray
    first_pos: np.ndarray  # first listed session position per ticker (-1 = no bars)
    bench: dict = field(default_factory=dict)  # name -> (4, T) arrays o,h,l,c  (split mode, benchmark)
    snapshot_id: str = ""
    snapshot_hash: str = ""
    excluded: dict = field(default_factory=dict)
    end_bound: pd.Timestamp = DEV_END
    label: str = LABEL

    def assert_mode(self, mode: str) -> None:
        if self.mode != mode:
            raise MixedModeError(f"panel is {self.mode!r}, run asks for {mode!r}")

    @property
    def n(self) -> int:
        return len(self.tickers)

    def pos(self, date) -> int:
        return int(self.dates.searchsorted(pd.Timestamp(date)))


def load_panel(snapshot_dir: Path, mode: str, *, end: pd.Timestamp = DEV_END, start=PANEL_START,
               tickers: list[str] | None = None, check_hash: bool = True, open_holdout: bool = False) -> Panel:
    """Load the snapshot clipped at `end` (default = end of development period: hold-out data is not
    even in memory unless `open_holdout=True`, which callers must log as the one allowed opening)."""
    if mode not in MODES:
        raise ValueError(mode)
    if end > DEV_END and not open_holdout:
        raise PermissionError("hold-out (2018-01+) is closed; protocol §4.2")
    snapshot_dir = Path(snapshot_dir)
    if check_hash:
        verify(snapshot_dir)
    man = json.loads((snapshot_dir / "manifest.json").read_text())
    rep = json.loads((snapshot_dir / "quality_report.json").read_text())
    excluded = rep["excluded_instruments"]
    bdir = snapshot_dir / "benchmarks"
    spx = pd.read_parquet(bdir / "SP500_PRICE.parquet")
    cal = pd.DatetimeIndex(spx.index)
    dates = cal[(cal >= start) & (cal <= end)]
    T = len(dates)
    names = sorted(p.stem for p in (snapshot_dir / "bars").glob("*.parquet"))
    if tickers is not None:
        names = [t for t in names if t in set(tickers)]
    names = [t for t in names if t not in excluded]
    n = len(names)
    O, H, L, C, V = (np.full((n, T), np.nan) for _ in range(5))
    st = np.full((n, T), PRE, dtype=np.uint8)
    first = np.full(n, -1, dtype=np.int64)
    for k, t in enumerate(names):
        df = pd.read_parquet(snapshot_dir / "bars" / f"{t}.parquet").reindex(dates)
        s = df["status"].map(_ST).fillna(PRE).to_numpy().astype(np.uint8)
        st[k] = s
        listed = np.flatnonzero(s != PRE)
        first[k] = listed[0] if len(listed) else -1
        f = np.ones(T)
        if mode == "split+dividend":
            f = (df["adj_close"] / df["close"]).to_numpy(float)
        ok = s == VALID
        for arr, col in ((O, "open"), (H, "high"), (L, "low"), (C, "close")):
            arr[k] = np.where(ok, df[col].to_numpy(float) * f, np.nan)
        V[k] = np.where(ok, df["volume"].to_numpy(float), np.nan)
    bench = {}
    for p in sorted(bdir.glob("*.parquet")):
        b = pd.read_parquet(p).reindex(dates)
        bench[p.stem] = np.vstack([b[c].to_numpy(float) for c in ("open", "high", "low", "close")])
    return Panel(mode=mode, dates=dates, tickers=names, O=O, H=H, L=L, C=C, V=V, status=st, first_pos=first,
                 bench=bench, snapshot_id=man["data_snapshot_id"], snapshot_hash=man["data_snapshot_hash"],
                 excluded=excluded, end_bound=end)


def panel_from_frames(frames: dict[str, tuple[str, pd.DataFrame]], dates: pd.DatetimeIndex) -> Panel:
    """Build a panel from per-ticker (mode, frame[open..volume,status]) pairs. Used by tests and to
    prove that mixed adjustment modes are refused."""
    modes = {m for m, _ in frames.values()}
    if len(modes) != 1:
        raise MixedModeError(f"mixed adjustment modes in one run: {sorted(modes)}")
    mode = modes.pop()
    names = sorted(frames)
    T, n = len(dates), len(names)
    arrs = {c: np.full((n, T), np.nan) for c in "ohlcv"}
    st = np.full((n, T), PRE, dtype=np.uint8)
    first = np.full(n, -1, dtype=np.int64)
    for k, t in enumerate(names):
        df = frames[t][1].reindex(dates)
        s = df["status"].map(_ST).fillna(PRE).to_numpy().astype(np.uint8)
        st[k] = s
        listed = np.flatnonzero(s != PRE)
        first[k] = listed[0] if len(listed) else -1
        for c, col in zip("ohlcv", ("open", "high", "low", "close", "volume")):
            arrs[c][k] = np.where(s == VALID, df[col].to_numpy(float), np.nan)
    return Panel(mode=mode, dates=dates, tickers=names, O=arrs["o"], H=arrs["h"], L=arrs["l"], C=arrs["c"],
                 V=arrs["v"], status=st, first_pos=first, end_bound=dates.max())


@dataclass
class Bars:
    """Weekly / Monthly bars built from Daily. Only completed bars are kept."""
    freq: str
    O: np.ndarray
    H: np.ndarray
    L: np.ndarray
    C: np.ndarray
    V: np.ndarray
    end_pos: np.ndarray  # daily position of the bar's last session
    start_pos: np.ndarray
    end_dates: pd.DatetimeIndex
    periods: pd.PeriodIndex


def resample(p: Panel, freq: str, as_of: pd.Timestamp | None = None) -> Bars:
    """freq 'M' or 'W' (W-FRI). A bar is complete only if its period ended on/before `as_of`
    (default: panel end bound); the current partial bar is never returned (`02` §5)."""
    as_of = as_of or p.end_bound
    per = p.dates.to_period("M" if freq == "M" else "W-FRI")
    codes, uniq = pd.factorize(per)
    starts = np.flatnonzero(np.r_[True, codes[1:] != codes[:-1]])
    ends = np.r_[starts[1:] - 1, len(codes) - 1]
    keep = np.array([u.end_time.normalize() <= as_of for u in uniq])
    starts, ends, uniq = starts[keep], ends[keep], uniq[keep]
    all_starts = np.flatnonzero(np.r_[True, codes[1:] != codes[:-1]])
    unknown = np.add.reduceat(np.isnan(p.C) | np.isnan(p.H) | np.isnan(p.L) | np.isnan(p.O), all_starts, axis=1)
    unknown = (unknown > 0)[:, keep]  # any unknown session -> the whole bar is unknown (never filled)
    def mask(x):
        return np.where(unknown, np.nan, x)
    return Bars(freq=freq, O=mask(p.O[:, starts]), C=mask(p.C[:, ends]),
                H=mask(np.maximum.reduceat(p.H, all_starts, axis=1)[:, keep]),
                L=mask(np.minimum.reduceat(p.L, all_starts, axis=1)[:, keep]),
                V=mask(np.add.reduceat(p.V, all_starts, axis=1)[:, keep]),
                end_pos=ends, start_pos=starts, end_dates=p.dates[ends], periods=uniq)


def to_daily(b: Bars, x: np.ndarray, T: int) -> np.ndarray:
    """Map a (…, Tb) bar-indexed array to daily: value visible from the bar's last session onward
    (completed-bar-only). Positions before the first completed bar are NaN. NaN stays NaN (no fill)."""
    out = np.full(x.shape[:-1] + (T,), np.nan)
    idx = np.searchsorted(b.end_pos, np.arange(T), side="right") - 1
    ok = idx >= 0
    out[..., ok] = x[..., idx[ok]]
    return out
