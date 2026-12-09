"""Yahoo/yfinance price probe + per-date coverage. Records only existence facts (rows, first/last bar), never prices.

Per symbol the status is `ok` (history returned), `no_data` (provider says nothing exists / delisted / empty)
or `error` (anything else, e.g. throttling): errors are never counted as "no data" and the run is resumable.
"""
from __future__ import annotations

import datetime as dt
import json
import time
from pathlib import Path

import pandas as pd

from apexres.fetch import fetch_one

NO_DATA_MARKERS = ("empty result", "no data found", "possibly delisted", "not found", "no price data")


def probe_symbol(sym: str, history_fn=None) -> dict:
    try:
        df = fetch_one(sym, history_fn)
    except Exception as e:  # noqa: BLE001 - provider errors are heterogeneous
        msg = f"{type(e).__name__}: {e}"
        status = "no_data" if any(m in msg.lower() for m in NO_DATA_MARKERS) else "error"
        return {"symbol": sym, "status": status, "error": msg[:200]}
    return {"symbol": sym, "status": "ok", "rows": int(len(df)), "first": df.index.min().strftime("%Y-%m-%d"),
            "last": df.index.max().strftime("%Y-%m-%d")}


def load_status(path: Path) -> dict[str, dict]:
    """Latest record per symbol from the append-only JSONL log."""
    out: dict[str, dict] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                out[rec["symbol"]] = rec
    return out


def run_probe(symbols: list[str], log_path: Path, *, history_fn=None, pause: float = 0.3,
              sleep=time.sleep) -> dict[str, dict]:
    """Probe every symbol whose latest record is not ok/no_data. Append-only log; resumable."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    status = load_status(log_path)
    for sym in symbols:
        if status.get(sym, {}).get("status") in ("ok", "no_data"):
            continue
        rec = probe_symbol(sym, history_fn)
        rec["ts"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        with log_path.open("a") as f:
            f.write(json.dumps(rec) + "\n")
        status[sym] = rec
        sleep(pause)
    return status


def coverage_at(members: set[str], status: dict[str, dict], date: pd.Timestamp) -> dict:
    """Split `members` at `date` by what the provider returned. Priced = a bar range that contains `date`."""
    c = {"members": len(members), "priced": 0, "no_data": 0, "starts_after": 0, "ends_before": 0, "unprobed": 0,
         "error": 0}
    missing: list[str] = []
    priced: list[str] = []
    for s in sorted(members):
        rec = status.get(s)
        if rec is None:
            c["unprobed"] += 1
            missing.append(s)
        elif rec["status"] == "error":
            c["error"] += 1
            missing.append(s)
        elif rec["status"] == "no_data":
            c["no_data"] += 1
            missing.append(s)
        elif pd.Timestamp(rec["first"]) > date:
            c["starts_after"] += 1
            missing.append(s)
        elif pd.Timestamp(rec["last"]) < date:
            c["ends_before"] += 1
            missing.append(s)
        else:
            c["priced"] += 1
            priced.append(s)
    c["missing"] = missing
    c["priced_symbols"] = priced
    c["share_priced"] = round(c["priced"] / c["members"], 4) if c["members"] else None
    return c


def classify_missing(sym: str, av_delisted: set[str], m5_delisted: set[str]) -> str:
    """Listing-status evidence for a member without prices. Evidence labels only; Form 25 (M6) not run here."""
    a, b = sym in av_delisted, sym in m5_delisted
    return "av+m5" if a and b else "av_delisted" if a else "m5_delisting_event" if b else "no_listing_evidence"
