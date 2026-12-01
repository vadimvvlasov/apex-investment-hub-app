"""Fail-closed, resumable fetch into a build directory (never directly into a frozen snapshot).

No mock, synthetic, interpolated or silently skipped data: every ticker ends as `ok` or `failed`
in fetch_log.jsonl with its reason; failed tickers are listed in the manifest.
"""
from __future__ import annotations

import datetime as dt
import json
import time
from pathlib import Path

import pandas as pd

RAW_COLS = ["Open", "High", "Low", "Close", "Adj Close", "Volume", "Dividends", "Stock Splits"]


class RateLimitStop(RuntimeError):
    """Raised when the provider keeps throttling: the build stops (resumable), never fills gaps."""


def _log(path: Path, rec: dict) -> None:
    rec["ts"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with path.open("a") as f:
        f.write(json.dumps(rec) + "\n")


def fetch_one(symbol: str, history_fn=None):
    """Return raw DataFrame (index = exchange-local date) or raise."""
    if history_fn is None:
        import yfinance as yf

        def history_fn(s):
            return yf.Ticker(s).history(period="max", interval="1d", auto_adjust=False, actions=True,
                                        raise_errors=True)

    df = history_fn(symbol)
    if df is None or len(df) == 0:
        raise ValueError("empty result")
    missing = [c for c in RAW_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"missing columns {missing}")
    df = df[RAW_COLS].copy()
    df.index = pd.DatetimeIndex(df.index).tz_localize(None).normalize()
    return df


def build(symbols: list[str], build_dir: Path, *, history_fn=None, retries: int = 4, base_sleep: float = 2.0,
          pause: float = 0.15, max_consecutive_throttle: int = 6, suffix: str = "") -> dict:
    """Fetch every symbol not yet ok in this build. Returns {ok, failed} sets. Resumable."""
    bars = build_dir / f"bars{suffix}"
    bars.mkdir(parents=True, exist_ok=True)
    log = build_dir / f"fetch_log{suffix}.jsonl"
    done = {f.stem for f in bars.glob("*.parquet")}
    consecutive = 0
    for sym in symbols:
        if sym in done:
            continue
        err = None
        for attempt in range(retries + 1):
            try:
                df = fetch_one(sym, history_fn)
                df.to_parquet(bars / f"{sym}.parquet")
                _log(log, {"symbol": sym, "status": "ok", "rows": len(df), "attempt": attempt})
                err = None
                consecutive = 0
                break
            except Exception as e:  # noqa: BLE001 - provider errors are heterogeneous
                err = f"{type(e).__name__}: {e}"
                throttled = "RateLimit" in type(e).__name__ or "429" in str(e) or "Too Many" in str(e)
                _log(log, {"symbol": sym, "status": "retry", "attempt": attempt, "error": err,
                           "throttled": throttled})
                if "empty result" in err or "delisted" in err.lower() or "No data found" in err:
                    break  # not a transient error: do not hammer
                time.sleep(base_sleep * (2 ** attempt))
        if err is not None:
            _log(log, {"symbol": sym, "status": "failed", "error": err})
            consecutive += 1 if ("RateLimit" in err or "429" in err or "Too Many" in err) else 0
            if consecutive >= max_consecutive_throttle:
                raise RateLimitStop(f"{consecutive} consecutive throttled tickers; build stopped, resumable")
        time.sleep(pause)
    return summarize(build_dir, suffix)


def summarize(build_dir: Path, suffix: str = "") -> dict:
    log = build_dir / f"fetch_log{suffix}.jsonl"
    last: dict[str, dict] = {}
    retries: dict[str, int] = {}
    if log.exists():
        for line in log.read_text().splitlines():
            r = json.loads(line)
            if r["status"] == "retry":
                retries[r["symbol"]] = retries.get(r["symbol"], 0) + 1
            else:
                last[r["symbol"]] = r
    ok = sorted(s for s, r in last.items() if r["status"] == "ok")
    failed = {s: r["error"] for s, r in last.items() if r["status"] == "failed"}
    return {"ok": ok, "failed": failed, "retries": retries}
