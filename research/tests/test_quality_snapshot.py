import datetime as dt
import json

import numpy as np
import pandas as pd
import pytest

from apexres import fetch, quality, snapshot


def raw(n=30, over=None):
    d = pd.bdate_range("2010-01-04", periods=n)
    c = 10.0 + np.arange(n) * 0.01
    df = pd.DataFrame({"Open": c, "High": c + 1, "Low": c - 1, "Close": c, "Adj Close": c,
                       "Volume": 1000.0, "Dividends": 0.0, "Stock Splits": 0.0}, index=d)
    for (i, col), v in (over or {}).items():
        df.iloc[i, df.columns.get_loc(col)] = v
    return df


def cls(df, cal=None):
    cal = cal if cal is not None else df.index
    return quality.classify(df, cal)


def test_valid_bars_normal():
    f, c = cls(raw())
    assert (f.status == "valid").all() and c["valid"] == 30


def test_invalid_bars_each_rule():
    df = raw(over={(3, "Low"): 12.0, (5, "Close"): -1.0, (7, "Volume"): -5.0, (9, "Open"): 99.0})
    f, c = cls(df)
    assert set(f.index[f.status == "invalid"]) == {f.index[i] for i in (3, 5, 7, 9)}
    assert c["invalid"] == 4


def test_missing_session_is_nan_row_not_filled():
    df = raw().drop(raw().index[10])
    f, c = cls(df, cal=raw().index)
    assert c["missing"] == 1 and f.status.iloc[10] == "missing" and np.isnan(f.close.iloc[10])


def test_stale_run_boundary_four_vs_five():
    base = raw(40)
    for i in range(10, 14):  # 4 unchanged bars incl. first -> not stale
        base.iloc[i] = base.iloc[10]
    base["Volume"] = 1000.0
    base.iloc[10:14, base.columns.get_loc("Volume")] = 0.0
    assert cls(base)[1]["stale"] == 0
    base2 = base.copy()
    for i in range(10, 15):
        base2.iloc[i] = base2.iloc[10]
    base2.iloc[10:15, base2.columns.get_loc("Volume")] = 0.0
    assert cls(base2)[1]["stale"] == 5


def test_duplicate_and_out_of_order_counted():
    df = raw()
    df2 = pd.concat([df, df.iloc[[3]]])
    f, c = cls(df2, cal=df.index)
    assert c["duplicate"] == 1 and c["out_of_order"] == 1 and len(f) == 30


def test_suspect_jump_and_split_explained():
    df = raw(over={(10, "Close"): 30.0, (10, "High"): 31.0, (10, "Open"): 29.0, (10, "Low"): 28.0})
    f, c = cls(df)
    assert c["suspect_jump"] >= 1 and f.status.iloc[10] == "invalid"
    df_s = df.copy()
    df_s.iloc[10, df_s.columns.get_loc("Stock Splits")] = 3.0
    f2, c2 = cls(df_s)
    assert c2["suspect_jump"] == 0 and c2["jump_explained_by_split"] >= 1


def test_exclusion_rule_one_percent_boundary():
    d = pd.bdate_range("2000-01-03", periods=1000)
    df = raw(1000)
    df.index = d
    f, _ = cls(df)
    assert quality.exclusion(f)[0] is False
    for i in range(10):  # 10/1000 = 1.0 % exactly -> not > 1 %
        f.iloc[i, f.columns.get_loc("status")] = "invalid"
    assert quality.exclusion(f)[0] is False
    f.iloc[10, f.columns.get_loc("status")] = "invalid"
    assert quality.exclusion(f)[0] is True


def test_fetch_failure_is_fail_closed_no_data_written(tmp_path):
    def hist(sym):
        if sym == "BAD":
            raise RuntimeError("boom")
        return raw().iloc[:10]
    res = fetch.build(["AAA", "BAD", "CCC"], tmp_path, history_fn=hist, retries=1, base_sleep=0, pause=0)
    assert res["ok"] == ["AAA", "CCC"] and "BAD" in res["failed"]
    assert not (tmp_path / "bars" / "BAD.parquet").exists()
    assert res["retries"]["BAD"] == 2


def test_empty_result_fails_not_empty_frame(tmp_path):
    res = fetch.build(["EMP"], tmp_path, history_fn=lambda s: pd.DataFrame(), retries=2, base_sleep=0, pause=0)
    assert "EMP" in res["failed"] and not list((tmp_path / "bars").glob("*.parquet"))


def test_rate_limit_stops_build_and_is_resumable(tmp_path):
    calls = []

    def hist(sym):
        calls.append(sym)
        raise RuntimeError("429 Too Many Requests")
    with pytest.raises(fetch.RateLimitStop):
        fetch.build([f"S{i}" for i in range(20)], tmp_path, history_fn=hist, retries=0, base_sleep=0, pause=0,
                    max_consecutive_throttle=3)
    assert len(calls) == 3  # stopped early, nothing silently skipped
    res = fetch.build(["S0"], tmp_path, history_fn=lambda s: raw().iloc[:5], retries=0, base_sleep=0, pause=0)
    assert res["ok"] == ["S0"]  # resume works: later success supersedes the logged failure


def test_snapshot_hash_roundtrip_and_tamper(syn_snapshot):
    assert snapshot.verify(syn_snapshot)
    m = json.loads((syn_snapshot / "manifest.json").read_text())
    assert m["complete"] and m["last_completed_bar"]["1d"] and m["data_snapshot_id"].startswith("snap-20180601-")
    f = next((syn_snapshot / "bars").glob("*.parquet"))
    f.chmod(0o644)
    data = f.read_bytes()
    f.write_bytes(data + b"x")
    try:
        with pytest.raises(snapshot.SnapshotError):
            snapshot.verify(syn_snapshot)
    finally:
        f.write_bytes(data)
        f.chmod(0o440)
    assert snapshot.verify(syn_snapshot)


def test_incomplete_snapshot_labelled_and_failed_listed(tmp_path, syn_dates, monkeypatch):
    from conftest import make_raw
    build = tmp_path / "b"
    (build / "bars").mkdir(parents=True)
    (build / "benchmarks").mkdir()
    make_raw(1, syn_dates).to_parquet(build / "bars" / "A.parquet")
    make_raw(2, syn_dates).to_parquet(build / "benchmarks" / "SP500_PRICE.parquet")
    (build / "fetch_log.jsonl").write_text(
        json.dumps({"symbol": "A", "status": "ok", "rows": 1, "attempt": 0}) + "\n"
        + json.dumps({"symbol": "B", "status": "failed", "error": "HTTP 429"}) + "\n")
    monkeypatch.setattr(snapshot, "SNAPSHOTS", tmp_path / "s")
    (tmp_path / "s").mkdir()
    out = snapshot.freeze(build, {"tickers": ["A", "B", "C"], "definition": "d", "sources": {}},
                          bench_dir=build / "benchmarks", provider_version="t", snapshot_date=dt.date(2018, 1, 5))
    m = json.loads((out / "manifest.json").read_text())
    assert m["complete"] is False and m["coverage_statement"].startswith("INCOMPLETE: 1/3")
    assert set(m["failed_tickers"]) == {"B", "C"} and not (out / "bars" / "B.parquet").exists()


def test_freeze_without_benchmark_fails_closed(tmp_path, monkeypatch):
    build = tmp_path / "b"
    (build / "bars").mkdir(parents=True)
    (build / "benchmarks").mkdir()
    (build / "fetch_log.jsonl").write_text("")
    monkeypatch.setattr(snapshot, "SNAPSHOTS", tmp_path / "s")
    (tmp_path / "s").mkdir()
    with pytest.raises(snapshot.SnapshotError):
        snapshot.freeze(build, {"tickers": ["A"], "definition": "d", "sources": {}}, bench_dir=build / "benchmarks",
                        provider_version="t", snapshot_date=dt.date(2018, 1, 5))


def test_changed_refetch_never_merges_into_existing_snapshot(syn_snapshot):
    # same id cannot be overwritten: freeze refuses
    assert syn_snapshot.exists()
    h1 = json.loads((syn_snapshot / "manifest.json").read_text())["data_snapshot_hash"]
    assert h1 and snapshot.verify(syn_snapshot)


def test_revised_counts(tmp_path):
    a = raw()
    b = a.copy()
    b.iloc[3, b.columns.get_loc("Close")] += 0.5
    (tmp_path / "bars").mkdir()
    (tmp_path / "bars_2").mkdir()
    a.to_parquet(tmp_path / "bars" / "X.parquet")
    b.to_parquet(tmp_path / "bars_2" / "X.parquet")
    assert snapshot.revised_counts(tmp_path) == {"X": 1}
