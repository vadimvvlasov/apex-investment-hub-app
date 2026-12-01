"""Resumable run driver for the pr-0.6 §6 budget (cap 209). Development period only.
Each run is saved under research/runs/<snapshot>/a06g/<run_key>/ (gitignored): manifest.json, metrics.json, trades.parquet,
candidates.parquet, equity.npy, invested.npy, nopen.npy. Completed runs are skipped on restart.
Phases (pr-0.6 §7): ref -> reused -> new (2x costs and repeats) -> subset (200 random-subset draws)."""
from __future__ import annotations

import json
import time
from copy import deepcopy
from pathlib import Path

import numpy as np
import pandas as pd

from .. import config
from ..a06f import candidates
from ..a06f.keys import SignalKeys
from ..data import DEV_END
from ..paths import RUNS, SNAPSHOTS
from ..runner import Engine, _jsonable
from . import (
    ARMS,
    CAP,
    N_DRAWS,
    N_HYPOTHESES,
    N_PRIMARY_TESTS,
    PO_APPROVAL_REF,
    PROTOCOL_VERSION,
    REFERENCE_HASH,
    REUSED,
    SEED_BASE,
    SNAPSHOT_ID,
    U0_LABEL,
    UPPER_BOUND,
    control,
)

RESULTS = Path(__file__).resolve().parents[4] / "docs/parameter-research/results"
IDX_9 = RESULTS / "run_index.csv"
IDX_23 = RESULTS / "a0.6f/run_index.csv"


def run_keys() -> list[dict]:
    ks = [{"key": k, "role": "reused", "source": v[0], "ref_id": v[1], "label_src": v[2]} for k, v in REUSED.items()]
    for h in ARMS:
        ks.append({"key": f"G-2x-{h}", "role": "arm-2x", "h": h})
    for h in ARMS:
        ks.append({"key": f"G-rep-{h}", "role": "arm-2x-repeat", "h": h, "repeat_of": f"G-2x-{h}"})
    for h, (_, _, arm_idx) in ARMS.items():
        for d in range(N_DRAWS):
            ks.append({"key": f"C-sub-{h}-{d:03d}", "role": "subset", "h": h, "draw": d, "arm_idx": arm_idx})
    assert len(ks) == CAP, len(ks)
    return ks


def out_dir(snapshot: str = SNAPSHOT_ID) -> Path:
    return RUNS / snapshot / "a06g"


def done(out: Path) -> set[str]:
    return {d.name for d in out.glob("*") if (d / "metrics.json").exists()}


def recorded_hashes() -> dict[str, str]:
    """Hash of every reused run as recorded in #9 (run_index.csv, by run_no) or #23 (a0.6f/run_index.csv, by run_key)."""
    i9 = dict(zip(pd.read_csv(IDX_9)["run_no"], pd.read_csv(IDX_9)["output_hash"]))
    i23 = pd.read_csv(IDX_23, comment=None, skiprows=1)
    i23 = dict(zip(i23["run_key"], i23["output_hash"]))
    return {k: (i9[v[1]] if v[0] == "9" else i23[v[1]]) for k, v in REUSED.items()}


def _block_r_spec(label: str) -> dict:
    return deepcopy(next(s for s in config.block_R() if s["label"] == label))


def spec_for(rk: dict) -> dict:
    role = rk["role"]
    if role == "reused":
        k = rk["key"]
        if k == "R-ref-2x":
            s = deepcopy(next(s for s in config.block_K() if s["label"] == "ref/cost2.0x"))
        elif k == "D-relaxed":
            s = deepcopy(config.block_ref()[0])  # the #23 run (pr-0.3 §3.12 reference parameters, cash constraint removed by hook)
        elif k == "R-ref":
            s = _block_r_spec(rk["label_src"])  # run 705: portfolio cap 10 % as in the arms; same output hash as the §3.12 reference
        else:
            s = _block_r_spec(rk["label_src"])
    else:
        s = _block_r_spec(ARMS[rk["h"]][0])
        if role in ("arm-2x", "arm-2x-repeat"):
            s["params"]["cost_mult"] = 2.0
    s["block"], s["label"] = "A06G", rk["key"]
    return s


def upper_bound(rk: dict) -> bool:
    """Exposure-raising / exposure-changing and relaxed-cash runs carry the UPPER-BOUND-NOT-A-RULE label."""
    return rk["key"] == "D-relaxed" or rk["key"].startswith(("G-", "C-sub-"))


class Driver:
    def __init__(self, snapshot: str = SNAPSHOT_ID):
        self.snapshot = snapshot
        self.eng = Engine(SNAPSHOTS / snapshot)
        self.eng.protocol_version, self.eng.po_approval_ref = PROTOCOL_VERSION, PO_APPROVAL_REF
        self.ctx = self.eng.context("split+dividend")
        assert self.ctx.p.dates[-1] <= DEV_END, "hold-out must not be loaded"
        self.sk = SignalKeys(self.ctx)
        self.rec = recorded_hashes()

    def n_arm(self, h: str) -> int:
        """Number of fills of the arm's real 1x run (pr-0.6 §3.2 n_arm)."""
        return int(len(pd.read_parquet(out_dir(self.snapshot) / f"G-1x-{h}" / "trades.parquet")))

    def hooks(self, rk: dict) -> dict:
        e = self.eng
        e.no_cash, e.subset_fn = False, None
        info = {"n_pool": None, "n_arm": None, "seed_sequence": None}
        if rk["key"] == "D-relaxed":
            e.no_cash = True
        elif rk["role"] == "subset":
            n_arm, d, ai = self.n_arm(rk["h"]), rk["draw"], rk["arm_idx"]
            e.subset_fn = lambda t: control.draw(len(t), n_arm, d, ai)
            info.update(n_arm=n_arm, seed_sequence=control.seed_sequence(d, ai))
        return info

    def extra(self, rk: dict, info: dict) -> dict:
        reused = None
        if rk["role"] == "reused":
            reused = {"source": f"#{rk['source']}", "id": rk["ref_id"], "label": rk["label_src"], "recorded_hash": self.rec[rk["key"]]}
        return {"protocol_version": PROTOCOL_VERSION, "po_approval_ref": PO_APPROVAL_REF, "task": "A0.6g (issue #25)",
                "run_key": rk["key"], "run_role": rk["role"], "hypothesis_id": rk.get("h"), "repeat_of": rk.get("repeat_of"),
                "reused": reused, "subset_draw": rk.get("draw"), "arm_index": rk.get("arm_idx"), "subset_base_seed": SEED_BASE,
                "n_hypotheses": N_HYPOTHESES, "n_primary_tests": N_PRIMARY_TESTS, "reference_hash_expected": REFERENCE_HASH,
                "label_u0": U0_LABEL, "label_upper_bound": UPPER_BOUND if upper_bound(rk) else None,
                "holdout": "NOT OPENED (2018-01..; not loaded)", **info}

    def run_one(self, rk: dict, out: Path) -> dict:
        info = self.hooks(rk)
        e = self.eng
        e.extra_manifest = {"a06g": self.extra(rk, info)}
        t = time.time()
        spec = spec_for(rk)
        res = e.run(spec)
        info["n_pool"] = int(len(e.last_candidates))
        e.extra_manifest["a06g"]["n_pool"] = info["n_pool"]
        res["manifest"]["a06g"]["n_pool"] = info["n_pool"]
        net = e.last_replay["net"]
        d = out / rk["key"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "manifest.json").write_text(json.dumps(_jsonable(res["manifest"]), indent=1, sort_keys=True))
        res["trades"].to_parquet(d / "trades.parquet")
        cand = candidates.build(self.ctx, e.last_candidates, net, self.sk, cm=float(spec["params"]["cost_mult"]))
        cand.to_parquet(d / "candidates.parquet")
        np.save(d / "equity.npy", net[0].astype(np.float64))
        np.save(d / "invested.npy", net[2].astype(np.float64))
        np.save(d / "nopen.npy", net[3].astype(np.float64))
        (d / "metrics.json").write_text(json.dumps(res["metrics"], indent=1, sort_keys=True))  # last = done marker
        e.no_cash, e.subset_fn = False, None
        return {"key": rk["key"], "hash": res["manifest"]["output_hash"], "seconds": round(time.time() - t, 2)}

    def check(self, rk: dict, r: dict, out: Path) -> None:
        if rk["key"] == "R-ref" and r["hash"] != REFERENCE_HASH:
            raise SystemExit(f"STOP: reference hash {r['hash']} != {REFERENCE_HASH}")
        if rk["role"] == "reused" and r["hash"] != self.rec[rk["key"]]:
            raise SystemExit(f"STOP: reused run {rk['key']} hash {r['hash']} != recorded {self.rec[rk['key']]}")
        if rk.get("repeat_of"):
            first = json.loads((out / rk["repeat_of"] / "manifest.json").read_text())["output_hash"]
            if first != r["hash"]:
                raise SystemExit(f"STOP: repeat {rk['key']} hash differs from {rk['repeat_of']}")

    def candidate_pool_check(self, out: Path) -> dict:
        """Same candidate pool in the three arms (pr-0.6 §4): count and the identifying columns equal; a difference stops the task."""
        cols = ["tk", "leg", "ep", "sb", "fill", "st0", "xp", "xpx", "rsn"]
        pools = {k: pd.read_parquet(out / k / "candidates.parquet")[cols] for k in ("R-ref", "G-1x-H-G1", "G-1x-H-G2")}
        base = pools["R-ref"]
        same = {k: bool(len(p) == len(base) and p.equals(base)) for k, p in pools.items()}
        if not all(same.values()):
            raise SystemExit(f"STOP: candidate pools differ across arms: {same}")
        return {"count": int(len(base)), "identical": same}

    def run_phase(self, phase: str) -> int:
        out = out_dir(self.snapshot)
        out.mkdir(parents=True, exist_ok=True)
        pick = {"ref": lambda k: k["key"] == "R-ref",
                "reused": lambda k: k["role"] == "reused" and k["key"] != "R-ref",
                "new": lambda k: k["role"] in ("arm-2x", "arm-2x-repeat"),
                "subset": lambda k: k["role"] == "subset"}[phase]
        if phase == "subset":
            pc = self.candidate_pool_check(out)
            (out / "candidate_pool_check.json").write_text(json.dumps(pc, indent=1))
        fin = done(out)
        n = 0
        with (out / "driver_log.jsonl").open("a") as log:
            for rk in run_keys():
                if not pick(rk) or rk["key"] in fin:
                    continue
                r = self.run_one(rk, out)
                n += 1
                self.check(rk, r, out)
                log.write(json.dumps(r) + "\n")
                log.flush()
                print(f"{rk['key']} {r['seconds']}s {r['hash'][:10]}", flush=True)
        print(f"phase {phase}: {n} runs; saved {len(done(out))}", flush=True)
        return 0
