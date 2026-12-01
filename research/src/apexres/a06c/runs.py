"""Resumable run driver for the 221 pre-registered strategy runs (pr-0.4 §6). Development period only.
Each run is saved under research/runs/<snapshot>/a06c/<run_key>/ (gitignored): manifest.json, metrics.json,
trades.parquet, equity.npy (daily net equity). Completed runs are skipped on restart."""
from __future__ import annotations

import json
import time
from copy import deepcopy
from pathlib import Path

import numpy as np

from .. import config
from ..data import DEV_END
from ..paths import RUNS, SNAPSHOTS
from ..runner import Engine, _jsonable
from . import (
    HYPOTHESES,
    N_BOOT,
    N_DRAWS,
    PO_APPROVAL_REF,
    PROTOCOL_VERSION,
    REFERENCE_HASH,
    SEED_BOOT,
    SEED_CTRL,
    SNAPSHOT_ID,
    TERCILE,
    W,
)
from .partb import Inputs

BUDGET = 221
SELECTION_RULE = ("top tercile (ceil(n/3) by rank, ties by instrument index) of the scored cross-section at the most "
                  "recent completed month-end <= signal date; no absolute cut-off; unscored = excluded")


def run_keys() -> list[dict]:
    ks = [{"key": "A-ref", "block": "A", "kind": "ref"}, {"key": "A-repeat", "block": "A", "kind": "ref", "repeat_of": "A-ref"},
          {"key": "A-gross", "block": "A", "kind": "ref", "cost_mult": 0.0}]
    for h in HYPOTHESES:
        ks.append({"key": f"B-filt-{h}", "block": "B", "kind": "filtered", "h": h})
    for h in HYPOTHESES:
        ks.append({"key": f"B-rep-{h}", "block": "B", "kind": "filtered", "h": h, "repeat_of": f"B-filt-{h}"})
    for h in HYPOTHESES:
        ks.append({"key": f"B-cost-{h}", "block": "B", "kind": "filtered", "h": h, "cost_mult": 2.0})
    for kind in ("T", "H6"):
        for d in range(N_DRAWS):
            ks.append({"key": f"B-rand-{kind}-{d:03d}", "block": "B", "kind": "random", "ctrl": kind, "draw": d})
    assert len(ks) == BUDGET, len(ks)
    return ks


def out_dir(snapshot: str = SNAPSHOT_ID) -> Path:
    return RUNS / snapshot / "a06c"


def done(out: Path) -> set[str]:
    return {d.name for d in out.glob("*") if (d / "metrics.json").exists()}


def _spec(rk: dict) -> dict:
    s = deepcopy(config.block_ref()[0])
    s["block"], s["label"] = "A06C", rk["key"]
    if "cost_mult" in rk:
        s["params"]["cost_mult"] = rk["cost_mult"]
    return s


class Driver:
    def __init__(self, snapshot: str = SNAPSHOT_ID):
        self.snapshot = snapshot
        self.eng = Engine(SNAPSHOTS / snapshot)
        self.eng.protocol_version, self.eng.po_approval_ref = PROTOCOL_VERSION, PO_APPROVAL_REF
        self.ctx = self.eng.context("split+dividend")
        assert self.ctx.p.dates[-1] <= DEV_END, "hold-out must not be loaded"
        self.inp = Inputs(self.ctx)
        self._draws: dict = {}
        self.daily_sel = {h: None for h in HYPOTHESES}

    def mask_for(self, rk: dict):
        from .selection import to_daily
        T = self.ctx.T
        ep = self.ctx.mo.end_pos
        if rk["kind"] == "ref":
            return None
        if rk["kind"] == "filtered":
            return to_daily(self.inp.sets[rk["h"]], ep, T)
        from .selection import control_draw
        return to_daily(control_draw(self.inp.scored, self.inp.sizes[rk["ctrl"]], rk["ctrl"], rk["draw"]), ep, T)

    def extra(self, rk: dict, mask) -> dict:
        h = rk.get("h")
        d = {"protocol_version": PROTOCOL_VERSION, "po_approval_ref": PO_APPROVAL_REF, "task": "A0.6c (issue #20)",
             "run_key": rk["key"], "run_role": {"ref": "A reference / repeat / gross", "filtered": "B filtered strategy (H1-H6)",
                                                  "random": "B random-subset control"}[rk["kind"]],
             "hypothesis_id": h, "characteristic_ids": list(HYPOTHESES[h]) if h else None, "W_months": W,
             "min_index_down_months": 12, "forward_window_months": 12, "selection_rule": SELECTION_RULE if mask is not None else "none (unfiltered reference)",
             "bootstrap_seed": SEED_BOOT, "bootstrap_resamples": N_BOOT, "control_seed_base": SEED_CTRL,
             "control_seed_sequence": ([SEED_CTRL, {"T": 0, "H6": 1}[rk["ctrl"]], rk["draw"]] if rk["kind"] == "random" else None),
             "control_kind": rk.get("ctrl"), "control_draw": rk.get("draw"), "repeat_of": rk.get("repeat_of"),
             "n_hypotheses": len(HYPOTHESES), "n_primary_tests": 12, "n_strategy_runs_total": BUDGET,
             "tercile_fraction": TERCILE, "reference_hash_expected": REFERENCE_HASH,
             "mask_true_share_of_dev_days": None if mask is None else float(mask[:, self.ctx.t0:].mean()),
             "holdout": "NOT OPENED (2018-01..; not loaded)"}
        return d

    def run_one(self, rk: dict, out: Path) -> dict:
        mask = self.mask_for(rk)
        self.eng.entry_mask = mask
        self.eng.extra_manifest = {"a06c": self.extra(rk, mask)}
        t = time.time()
        res = self.eng.run(_spec(rk))
        eq = self.eng.last_replay["net"][0].astype(np.float32)
        d = out / rk["key"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "manifest.json").write_text(json.dumps(_jsonable(res["manifest"]), indent=1, sort_keys=True))
        res["trades"].to_parquet(d / "trades.parquet")
        np.save(d / "equity.npy", eq)
        (d / "metrics.json").write_text(json.dumps(res["metrics"], indent=1, sort_keys=True))  # written last = done marker
        self.eng.entry_mask = None
        return {"key": rk["key"], "hash": res["manifest"]["output_hash"], "seconds": round(time.time() - t, 2)}

    def run_all(self, limit: int | None = None) -> int:
        out = out_dir(self.snapshot)
        out.mkdir(parents=True, exist_ok=True)
        keys = run_keys()
        fin = done(out)
        n = 0
        t0 = time.time()
        with (out / "driver_log.jsonl").open("a") as log:
            for rk in keys:
                if rk["key"] in fin:
                    continue
                if limit is not None and n >= limit:
                    break
                r = self.run_one(rk, out)
                n += 1
                if rk["key"] == "A-ref" and r["hash"] != REFERENCE_HASH:
                    log.write(json.dumps({**r, "STOP": "reference hash mismatch"}) + "\n")
                    raise SystemExit(f"STOP: reference hash {r['hash']} != {REFERENCE_HASH}")
                log.write(json.dumps(r) + "\n")
                log.flush()
                print(f"{len(fin) + n}/{BUDGET} {rk['key']} {r['seconds']}s {r['hash'][:10]}", flush=True)
        print(f"session done: {n} runs in {time.time() - t0:.0f}s; saved {len(done(out))}/{BUDGET}", flush=True)
        return 0
