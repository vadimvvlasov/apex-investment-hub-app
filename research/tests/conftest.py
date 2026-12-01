"""SYNTHETIC fixtures: random-walk data used ONLY to test sandbox code. Never reported as results."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
import pytest

from apexres import snapshot
from apexres.fetch import RAW_COLS

SYN = "SYNTHETIC test data - not history"


def make_raw(seed: int, dates: pd.DatetimeIndex, start_pos: int = 0, drift_cycle: bool = True) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n = len(dates) - start_pos
    mu = np.zeros(n)
    block = 0
    i = 0
    while i < n:
        ln = int(rng.integers(250, 900))
        mu[i:i + ln] = [0.0014, 0.0, 0.0009, -0.0005][block % 4] if drift_cycle else 0.0004
        i += ln
        block += 1
    r = mu + rng.normal(0, 0.014, n)
    close = 20 * np.exp(np.cumsum(r))
    op = np.r_[close[0], close[:-1]] * (1 + rng.normal(0, 0.003, n))
    hi = np.maximum(op, close) * (1 + np.abs(rng.normal(0, 0.006, n)))
    lo = np.minimum(op, close) * (1 - np.abs(rng.normal(0, 0.006, n)))
    df = pd.DataFrame({"Open": op, "High": hi, "Low": lo, "Close": close, "Adj Close": close * 0.98,
                       "Volume": rng.integers(1_500_000, 4_000_000, n).astype(float),
                       "Dividends": 0.0, "Stock Splits": 0.0}, index=dates[start_pos:])
    return df[RAW_COLS]


@pytest.fixture(scope="session")
def syn_dates():
    return pd.bdate_range("1990-01-01", "2017-12-29")


@pytest.fixture(scope="session")
def syn_snapshot(tmp_path_factory, syn_dates):
    """A frozen SYNTHETIC snapshot of 24 tickers (own tmp dir; never in data/)."""
    root = tmp_path_factory.mktemp("syn")
    build = root / "build"
    (build / "bars").mkdir(parents=True)
    (build / "benchmarks").mkdir()
    tickers = [f"T{i:02d}" for i in range(24)]
    for i, t in enumerate(tickers):
        make_raw(100 + i, syn_dates, start_pos=0 if i % 3 else 300).to_parquet(build / "bars" / f"{t}.parquet")
    spx = make_raw(7, syn_dates)
    spx.to_parquet(build / "benchmarks" / "SP500_PRICE.parquet")
    spx.to_parquet(build / "benchmarks" / "SP500_TR.parquet")
    logs = [{"symbol": t, "status": "ok", "rows": 1, "attempt": 0, "ts": "x"} for t in tickers]
    (build / "fetch_log.jsonl").write_text("\n".join(json.dumps(r) for r in logs) + "\n")
    u = {"tickers": tickers, "definition": SYN, "sources": {"SYN": {"url": "none", "count": 24}}}
    import apexres.snapshot as sn
    old = sn.SNAPSHOTS
    sn.SNAPSHOTS = root / "snaps"
    sn.SNAPSHOTS.mkdir()
    import datetime as dt
    out = snapshot.freeze(build, u, bench_dir=build / "benchmarks", provider_version="synthetic",
                          snapshot_date=dt.date(2018, 6, 1))
    sn.SNAPSHOTS = old
    return out
