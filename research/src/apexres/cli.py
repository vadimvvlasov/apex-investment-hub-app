"""CLI: python -m apexres.cli <fetch|freeze|verify|...>"""
from __future__ import annotations

import argparse
import json
import sys
from importlib.metadata import version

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
    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
