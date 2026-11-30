"""Freeze a fetch build into an immutable, hashed parquet snapshot with a manifest.

Snapshot layout (outside git):  data/snapshots/<id>/{bars/<T>.parquet, benchmarks/<B>.parquet,
manifest.json, quality_report.json}. The manifest holds sha256 over all files; `verify` re-hashes.
A re-fetch that differs never merges into an existing snapshot: it makes a new id.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import stat
from pathlib import Path

import pandas as pd

from . import LABEL, PROTOCOL_VERSION, quality
from .fetch import summarize
from .paths import SNAPSHOTS


class SnapshotError(RuntimeError):
    pass


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def hash_tree(root: Path, exclude=("manifest.json",)) -> tuple[str, dict[str, str]]:
    files = {}
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.name not in exclude:
            files[p.relative_to(root).as_posix()] = sha256_file(p)
    agg = hashlib.sha256()
    for k in sorted(files):
        agg.update(f"{k}\0{files[k]}\n".encode())
    return agg.hexdigest(), files


def last_completed_bar(index: pd.DatetimeIndex, snapshot_date: dt.date) -> dict:
    """Last completed bar per timeframe. Today's (possibly partial) daily bar is never used."""
    idx = index[index.date < snapshot_date]
    d = idx.max()
    wk = idx.to_series().groupby(idx.to_period("W-FRI")).max()
    mo = idx.to_series().groupby(idx.to_period("M")).max()
    # a weekly/monthly bar is complete only if its period ended before the snapshot date
    wk_done = [t for p, t in wk.items() if p.end_time.date() < snapshot_date]
    mo_done = [t for p, t in mo.items() if p.end_time.date() < snapshot_date]
    return {"1d": str(d.date()), "1w": str(wk_done[-1].date()) if wk_done else None,
            "1mo": str(mo_done[-1].date()) if mo_done else None}


def freeze(build_dir: Path, universe: dict, *, bench_dir: Path, provider_version: str,
           snapshot_date: dt.date | None = None, revised: dict | None = None,
           required_benchmarks=("SP500_PRICE",)) -> Path:
    snapshot_date = snapshot_date or dt.datetime.now(dt.timezone.utc).date()
    summ = summarize(build_dir)
    tickers = universe["tickers"]
    failed = {t: summ["failed"].get(t, "never fetched") for t in tickers if t not in summ["ok"]}
    # benchmarks: required for calendar; fail closed without them
    bench = {}
    for name in required_benchmarks:
        p = bench_dir / f"{name}.parquet"
        if not p.exists():
            raise SnapshotError(f"required benchmark {name} not fetched; no calendar -> cannot freeze")
        bench[name] = pd.read_parquet(p)
    for p in bench_dir.glob("*.parquet"):
        bench.setdefault(p.stem, pd.read_parquet(p))
    cal_full = pd.DatetimeIndex(bench["SP500_PRICE"].index)
    calendar = cal_full[cal_full.date < snapshot_date]  # exclude today's partial bar

    tmp = SNAPSHOTS / f".building-{os.getpid()}"
    if tmp.exists():
        raise SnapshotError(f"{tmp} exists")
    (tmp / "bars").mkdir(parents=True)
    (tmp / "benchmarks").mkdir()
    per: dict[str, dict] = {}
    excluded: dict[str, str] = {}
    for t in summ["ok"]:
        raw = pd.read_parquet(build_dir / "bars" / f"{t}.parquet")
        raw = raw[raw.index < pd.Timestamp(snapshot_date)]
        df, counts = quality.classify(raw, calendar)
        df["provider"] = "yfinance"
        df.to_parquet(tmp / "bars" / f"{t}.parquet")
        per[t] = counts
        if revised and t in revised:
            per[t]["revised"] = revised[t]
        ex, why = quality.exclusion(df)
        if ex:
            excluded[t] = why
    for name, b in bench.items():
        b = b[b.index < pd.Timestamp(snapshot_date)].copy()
        b.columns = [c.lower().replace(" ", "_") for c in b.columns]
        b.to_parquet(tmp / "benchmarks" / f"{name}.parquet")

    total = {k: sum(c.get(k, 0) for c in per.values())
             for k in ("rows", "sessions", "missing", "stale", "invalid", "suspect_jump", "duplicate",
                       "out_of_order", "off_calendar", "jump_explained_by_split", "revised", "valid")}
    report = {
        "label": LABEL, "protocol_version": PROTOCOL_VERSION,
        "coverage": {"universe_size": len(tickers), "fetched": len(summ["ok"]), "failed": len(failed),
                     "coverage_pct": round(100 * len(summ["ok"]) / len(tickers), 2),
                     "excluded_by_quality_rule": len(excluded)},
        "totals": total, "excluded_instruments": excluded, "failed_tickers": failed,
        "per_instrument": per,
        "revised_checked": revised is not None,
    }
    (tmp / "quality_report.json").write_text(json.dumps(report, indent=1, sort_keys=True))
    digest, files = hash_tree(tmp)
    snap_id = f"snap-{snapshot_date:%Y%m%d}-{digest[:8]}"
    first_bars = {t: str(pd.read_parquet(tmp / "bars" / f"{t}.parquet").index.min().date()) for t in summ["ok"]}
    manifest = {
        "data_snapshot_id": snap_id, "data_snapshot_hash": digest, "file_count": len(files),
        "complete": not failed,
        "coverage_statement": (
            "COMPLETE" if not failed else
            f"INCOMPLETE: {len(summ['ok'])}/{len(tickers)} U0 tickers fetched ({report['coverage']['coverage_pct']} %)"),
        "data_provider": "yfinance (Yahoo Finance, unofficial; personal research only, D-017)",
        "provider_version": provider_version,
        "fetch_time_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "snapshot_date": str(snapshot_date),
        "last_completed_bar": last_completed_bar(calendar, snapshot_date) if len(calendar) else None,
        "adjustment_modes": {
            "split": "OHLC as returned by provider (split-adjusted), volume split-adjusted",
            "split+dividend": "OHLC scaled by adj_close/close; volume split-adjusted",
            "note": "both derived from the same fetch; one mode per run, never mixed (protocol §3.10)"},
        "weekly_monthly": "derived from Daily by the sandbox on the benchmark (exchange) calendar; completed bars only",
        "calendar_source": "^GSPC daily dates",
        "universe": {"id": "U0", "definition": universe["definition"], "sources": universe["sources"],
                     "size": len(tickers)},
        "benchmarks": {k: {"rows": len(v)} for k, v in bench.items()},
        "failed_tickers": failed, "fetch_retries": summ["retries"],
        "first_bar": first_bars, "label": LABEL, "protocol_version": PROTOCOL_VERSION,
        "files": files,
    }
    (tmp / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    final = SNAPSHOTS / snap_id
    if final.exists():
        raise SnapshotError(f"{final} already exists; snapshots are never overwritten or merged")
    tmp.rename(final)
    for p in final.rglob("*"):  # read-only
        if p.is_file():
            p.chmod(stat.S_IRUSR | stat.S_IRGRP)
    return final


def verify(snapshot_dir: Path) -> bool:
    """Re-hash all files and compare to the manifest. Raises on mismatch."""
    m = json.loads((snapshot_dir / "manifest.json").read_text())
    digest, files = hash_tree(snapshot_dir)
    if digest != m["data_snapshot_hash"] or files != m["files"]:
        raise SnapshotError("snapshot hash mismatch: files changed since freeze")
    return True


def revised_counts(build_dir: Path, suffix: str = "_2") -> dict[str, int]:
    """Count bars that differ between two fetches of the same build (protocol §7.3 `revised`).

    Tickers present in only one pass are not compared (reported as absent from the dict)."""
    out: dict[str, int] = {}
    a_dir, b_dir = build_dir / "bars", build_dir / f"bars{suffix}"
    for pa in sorted(a_dir.glob("*.parquet")):
        pb = b_dir / pa.name
        if not pb.exists():
            continue
        a, b = pd.read_parquet(pa), pd.read_parquet(pb)
        common = a.index.intersection(b.index)
        da = a.loc[common].fillna(-1).to_numpy(float)
        db = b.loc[common].fillna(-1).to_numpy(float)
        out[pa.stem] = int((da != db).any(axis=1).sum())
    return out
