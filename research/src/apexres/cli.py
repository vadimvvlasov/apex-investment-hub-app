"""CLI: python -m apexres.cli <fetch|freeze|verify|...>"""
from __future__ import annotations

import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

import pandas as pd

from . import fetch, snapshot, universe
from .paths import BUILDS, SNAPSHOTS


def cmd_fetch(a) -> int:
    BUILDS.mkdir(parents=True, exist_ok=True)
    bdir = BUILDS / a.build
    bdir.mkdir(exist_ok=True)
    upath = bdir / "universe.json"
    if upath.exists():
        u = json.loads(upath.read_text())
    else:
        u = universe.fetch_universe()
        universe.save_universe(u, upath)
    print(f"U0: {len(u['tickers'])} tickers", flush=True)
    bench_dir = bdir / "benchmarks"
    bench_dir.mkdir(exist_ok=True)
    res = fetch.build(list(universe.BENCHMARKS.values()), bdir / "_bench", suffix="")
    for name, sym in universe.BENCHMARKS.items():
        src = bdir / "_bench" / "bars" / f"{sym}.parquet"
        if src.exists():
            pd.read_parquet(src).to_parquet(bench_dir / f"{name}.parquet")
    print("benchmarks failed:", res["failed"], flush=True)
    syms = u["tickers"][: a.limit] if a.limit else u["tickers"]
    try:
        res = fetch.build(syms, bdir, pause=a.pause)
    except fetch.RateLimitStop as e:
        print("STOPPED:", e, flush=True)
        return 2
    print(f"ok={len(res['ok'])} failed={len(res['failed'])}", flush=True)
    return 0


def cmd_second_pass(a) -> int:
    bdir = BUILDS / a.build
    u = json.loads((bdir / "universe.json").read_text())
    syms = u["tickers"][: a.limit] if a.limit else u["tickers"]
    try:
        res = fetch.build(syms, bdir, suffix="_2", pause=a.pause)
    except fetch.RateLimitStop as e:
        print("STOPPED:", e, flush=True)
        return 2
    print(f"pass2 ok={len(res['ok'])} failed={len(res['failed'])}", flush=True)
    return 0


def cmd_freeze(a) -> int:
    bdir = BUILDS / a.build
    u = json.loads((bdir / "universe.json").read_text())
    revised = snapshot.revised_counts(bdir) if a.with_revised else None
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    out = snapshot.freeze(bdir, u, bench_dir=bdir / "benchmarks", provider_version=f"yfinance {version('yfinance')}",
                          revised=revised)
    print("frozen:", out)
    return 0


def cmd_verify(a) -> int:
    snapshot.verify(SNAPSHOTS / a.snapshot)
    print("hash OK")
    return 0


def cmd_bench(a) -> int:
    """Benchmark ONE cold reference run (full timing incl. panel load and cache builds) and project <= 800."""
    import time

    from . import config
    from .runner import Engine

    eng = Engine(SNAPSHOTS / a.snapshot)
    spec = config.block_ref()[0]
    t = time.time()
    res = eng.run(spec)
    wall = time.time() - t
    out = {"snapshot": a.snapshot, "run_wall_seconds_cold": round(wall, 2), "stage_seconds": {k: round(v, 2) for k, v in eng.timings.items()},
           "output_hash": res["manifest"]["output_hash"], "panel": {"tickers": eng.context(spec["params"]["mode"]).p.n}}
    print(json.dumps(out, indent=1))
    return 0


def cmd_batch(a) -> int:
    from .batch import run_batch
    return run_batch(a.snapshot, a.limit)


def cmd_integrity(a) -> int:
    """Integrity checks on the real snapshot (protocol §6.1); writes a JSON record."""
    import time

    from . import config, integrity
    from .data import DEV_END
    from .runner import Engine

    eng = Engine(SNAPSHOTS / a.snapshot)
    ref = config.block_ref()[0]
    t0 = time.time()
    out = {"snapshot": a.snapshot, "reference_label": "reference configuration (§3.12)"}
    out["truncation"] = integrity.truncation_check(eng, ref, a.cuts)
    out["same_close"] = integrity.same_close_check(eng, ref)
    p = eng.context("split+dividend").p
    out["sma_null"] = {str(n): integrity.sma_null_check(p, n) for n in (20, 50, 200)}
    out["reproducibility"] = integrity.reproducibility(eng, ref)
    out["panel_end"] = str(p.dates[-1].date())
    out["holdout_not_loaded"] = bool(p.dates[-1] <= DEV_END)
    try:
        from .data import load_panel
        load_panel(SNAPSHOTS / a.snapshot, "split+dividend", end=DEV_END + pd.Timedelta(days=1), check_hash=False)
        out["holdout_guard"] = "FAIL: loading past dev end was allowed"
    except PermissionError:
        out["holdout_guard"] = "ok: loading past 2017-12-31 raises PermissionError"
    out["seconds"] = round(time.time() - t0, 1)
    out["ok"] = (out["truncation"]["ok"] and out["same_close"]["ok"] and all(v["ok"] for v in out["sma_null"].values())
                 and out["reproducibility"]["ok"] and out["holdout_not_loaded"] and out["holdout_guard"].startswith("ok"))
    Path(a.out).write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({k: v for k, v in out.items() if k != "truncation"}, indent=1, default=str))
    print("truncation ok:", out["truncation"]["ok"], {c: all(v.values()) for c, v in out["truncation"]["cuts"].items()})
    return 0 if out["ok"] else 1


def cmd_report(a) -> int:
    from . import report
    from .paths import RUNS
    report.finalize(RUNS / a.snapshot, Path(a.out), SNAPSHOTS / a.snapshot)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--build", required=True)
    f.add_argument("--limit", type=int)
    f.add_argument("--pause", type=float, default=0.2)
    f.set_defaults(fn=cmd_fetch)
    s2 = sub.add_parser("second-pass")
    s2.add_argument("--build", required=True)
    s2.add_argument("--limit", type=int)
    s2.add_argument("--pause", type=float, default=0.2)
    s2.set_defaults(fn=cmd_second_pass)
    z = sub.add_parser("freeze")
    z.add_argument("--build", required=True)
    z.add_argument("--with-revised", action="store_true")
    z.set_defaults(fn=cmd_freeze)
    v = sub.add_parser("verify")
    v.add_argument("--snapshot", required=True)
    v.set_defaults(fn=cmd_verify)
    b = sub.add_parser("bench")
    b.add_argument("--snapshot", required=True)
    b.set_defaults(fn=cmd_bench)
    bt = sub.add_parser("batch")
    bt.add_argument("--snapshot", required=True)
    bt.add_argument("--limit", type=int)
    bt.set_defaults(fn=cmd_batch)
    ig = sub.add_parser("integrity")
    ig.add_argument("--snapshot", required=True)
    ig.add_argument("--out", required=True)
    ig.add_argument("--cuts", nargs="+", default=["2003-09-30", "2008-12-31", "2012-06-29", "2016-03-31"])
    ig.set_defaults(fn=cmd_integrity)
    rp = sub.add_parser("report")
    rp.add_argument("--snapshot", required=True)
    rp.add_argument("--out", required=True)
    rp.set_defaults(fn=cmd_report)
    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
