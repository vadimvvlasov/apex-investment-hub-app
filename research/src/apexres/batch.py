"""Resumable batch driver (protocol §3.11). One process: the panel is loaded once per adjustment mode and every
derived array is cached in `Ctx` (signals are reused where only sim/exit/risk parameters change).
Development period only; hold-out data is never loaded. Results go to the gitignored `runs/<snapshot>/`."""
from __future__ import annotations

import json
import time
from pathlib import Path

from . import config
from .paths import RUNS, SNAPSHOTS
from .runner import Engine, save_run


def done_runs(out: Path) -> set[int]:
    return {int(d.name.split("-")[0]) for d in out.glob("[0-9]*-*") if (d / "metrics.json").exists()}


def run_batch(snapshot: str, limit: int | None = None) -> int:
    out = RUNS / snapshot
    out.mkdir(parents=True, exist_ok=True)
    specs = config.all_specs()
    assert len(specs) <= config.RUN_BUDGET
    done = done_runs(out)
    eng = Engine(SNAPSHOTS / snapshot)
    t0 = time.time()
    n = 0
    with (out / "batch_log.jsonl").open("a") as log:
        for spec in specs:
            if spec["run_no"] in done:
                continue
            if limit is not None and n >= limit:
                break
            t = time.time()
            res = eng.run(spec)
            save_run(res, out)
            n += 1
            log.write(json.dumps({"run_no": spec["run_no"], "block": spec["block"], "label": spec["label"],
                                  "seconds": round(time.time() - t, 2),
                                  "output_hash": res["manifest"]["output_hash"]}) + "\n")
            log.flush()
            print(f"run {spec['run_no']}/{len(specs)} {spec['block']} {spec['label']} {time.time() - t:.1f}s", flush=True)
    print(f"batch session done: {n} runs in {time.time() - t0:.0f}s; total saved {len(done_runs(out))}/{len(specs)}",
          flush=True)
    return 0
