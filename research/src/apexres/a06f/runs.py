"""Resumable run driver for the pr-0.5 §6 budget (cap 125; 16 if the S4 precondition fails). Development period only.
Each run is saved under research/runs/<snapshot>/a06f/<run_key>/ (gitignored): manifest.json, metrics.json,
trades.parquet, candidates.parquet (all entry candidates with replay status), equity.npy. Completed runs are skipped
on restart. Phases follow pr-0.5 §7: ref -> exit -> (S4 check) -> order -> desc."""
from __future__ import annotations

import json
import time
from copy import deepcopy
from pathlib import Path

import numpy as np
import pandas as pd

from .. import config
from ..data import DEV_END
from ..paths import RUNS, SNAPSHOTS
from ..runner import Engine, _jsonable
from . import (
    CAP_FULL,
    CAP_REDUCED,
    EXIT_H,
    EXIT_RUN_LABEL,
    N_BOOT,
    N_DRAWS,
    N_HYPOTHESES,
    N_PRIMARY_TESTS,
    ORDER_H,
    PO_APPROVAL_REF,
    PROTOCOL_VERSION,
    REFERENCE_HASH,
    REUSED,
    SEED_BOOT,
    SEED_ORDER,
    SNAPSHOT_ID,
    candidates,
    keys,
    oracle,
)

MIN_MIXED_BARS = 30  # pr-0.3 §4.4 minimum, pr-0.5 §3.2 precondition
RECORDED_INDEX = Path(__file__).resolve().parents[4] / "docs/parameter-research/results/run_index.csv"


def run_keys(ordering: bool = True) -> list[dict]:
    ks = [{"key": k, "role": "reused", "run_no_9": v[0], "label_9": v[1]} for k, v in REUSED.items()]
    for h in EXIT_H:
        ks.append({"key": f"X-2x-{h}", "role": "exit-2x", "h": h})
    if ordering:
        for h in ORDER_H:
            ks.append({"key": f"O-1x-{h}", "role": "order", "h": h})
        for h in ORDER_H:
            ks.append({"key": f"O-rep-{h}", "role": "order-repeat", "h": h, "repeat_of": f"O-1x-{h}"})
        for h in ORDER_H:
            ks.append({"key": f"O-2x-{h}", "role": "order-2x", "h": h})
        for d in range(N_DRAWS):
            ks.append({"key": f"O-rand-{d:03d}", "role": "random-order", "draw": d})
    for kk in ("relaxed", "oracle-best", "oracle-worst"):
        ks.append({"key": f"D-{kk}", "role": "descriptive", "kind": kk})
    for kk in ("relaxed", "oracle-best", "oracle-worst"):
        ks.append({"key": f"D-{kk}-repeat", "role": "descriptive-repeat", "kind": kk, "repeat_of": f"D-{kk}"})
    assert len(ks) == (CAP_FULL if ordering else CAP_REDUCED), len(ks)
    return ks


def out_dir(snapshot: str = SNAPSHOT_ID) -> Path:
    return RUNS / snapshot / "a06f"


def done(out: Path) -> set[str]:
    return {d.name for d in out.glob("*") if (d / "metrics.json").exists()}


def recorded_hashes() -> dict[int, str]:
    df = pd.read_csv(RECORDED_INDEX)
    return dict(zip(df["run_no"], df["output_hash"]))


def _x_spec(label: str) -> dict:
    return deepcopy(next(s for s in config.block_X() if s["label"] == label))


def spec_for(rk: dict) -> dict:
    role = rk["role"]
    if role == "reused":
        if rk["key"] == "R-ref-2x":
            s = deepcopy(next(s for s in config.block_K() if s["label"] == rk["label_9"]))
        else:
            s = _x_spec(rk["label_9"])
    elif role == "exit-2x":
        s = _x_spec(EXIT_RUN_LABEL[rk["h"]])
        s["params"]["cost_mult"] = 2.0
    else:
        s = deepcopy(config.block_ref()[0])
        if role == "order-2x":
            s["params"]["cost_mult"] = 2.0
    s["block"], s["label"] = "A06F", rk["key"]
    return s


class Driver:
    def __init__(self, snapshot: str = SNAPSHOT_ID):
        self.snapshot = snapshot
        self.eng = Engine(SNAPSHOTS / snapshot)
        self.eng.protocol_version, self.eng.po_approval_ref = PROTOCOL_VERSION, PO_APPROVAL_REF
        self.ctx = self.eng.context("split+dividend")
        assert self.ctx.p.dates[-1] <= DEV_END, "hold-out must not be loaded"
        self.sk = keys.SignalKeys(self.ctx)
        self.rec = recorded_hashes()

    # ---- hooks per run
    def hooks(self, rk: dict) -> dict:
        role, h = rk["role"], rk.get("h")
        e = self.eng
        e.priority_override, e.order_key_fn, e.no_cash = None, None, False
        info = {"ordering_key_id": None, "order_label": None}
        if role in ("order", "order-repeat", "order-2x"):
            e.order_key_fn = keys.make_order_fn(self.sk, ORDER_H[h])
            info["ordering_key_id"] = ORDER_H[h]
        elif role == "random-order":
            e.priority_override = np.random.default_rng(np.random.SeedSequence([SEED_ORDER, rk["draw"]])).random(self.ctx.p.n)
            info["ordering_key_id"] = "random per-ticker priority"
        elif role in ("descriptive", "descriptive-repeat"):
            kind = rk["kind"]
            if kind == "relaxed":
                e.no_cash = True
                info["order_label"] = "RELAXED-CASH-UPPER-BOUND (descriptive, not a rule, not a hypothesis)"
            else:
                e.order_key_fn = oracle.make_oracle_fn(kind == "oracle-best")
                info["ordering_key_id"] = f"oracle {kind}"
                info["order_label"] = oracle.LABEL
        return info

    def extra(self, rk: dict, info: dict) -> dict:
        h = rk.get("h")
        return {"protocol_version": PROTOCOL_VERSION, "po_approval_ref": PO_APPROVAL_REF, "task": "A0.6f (issue #23)",
                "run_key": rk["key"], "run_role": rk["role"], "hypothesis_id": h, "repeat_of": rk.get("repeat_of"),
                "reused_from_9": ({"run_no": rk["run_no_9"], "label": rk["label_9"], "recorded_hash": self.rec[rk["run_no_9"]]}
                                  if rk["role"] == "reused" else None),
                "random_order_seed_sequence": ([SEED_ORDER, rk["draw"]] if rk["role"] == "random-order" else None),
                "bootstrap_seed": SEED_BOOT, "bootstrap_resamples": N_BOOT, "order_seed_base": SEED_ORDER,
                "n_hypotheses": N_HYPOTHESES, "n_primary_tests": N_PRIMARY_TESTS, "reference_hash_expected": REFERENCE_HASH,
                "holdout": "NOT OPENED (2018-01..; not loaded)", **info}

    def run_one(self, rk: dict, out: Path) -> dict:
        info = self.hooks(rk)
        e = self.eng
        e.extra_manifest = {"a06f": self.extra(rk, info)}
        t = time.time()
        res = e.run(spec_for(rk))
        net = e.last_replay["net"]
        d = out / rk["key"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "manifest.json").write_text(json.dumps(_jsonable(res["manifest"]), indent=1, sort_keys=True))
        res["trades"].to_parquet(d / "trades.parquet")
        cand = candidates.build(self.ctx, e.last_candidates, net, self.sk, cm=float(spec_for(rk)["params"]["cost_mult"]))
        cand.to_parquet(d / "candidates.parquet")
        np.save(d / "equity.npy", net[0].astype(np.float32))
        (d / "metrics.json").write_text(json.dumps(res["metrics"], indent=1, sort_keys=True))  # last = done marker
        e.priority_override, e.order_key_fn, e.no_cash = None, None, False
        return {"key": rk["key"], "hash": res["manifest"]["output_hash"], "seconds": round(time.time() - t, 2)}

    def check(self, rk: dict, r: dict) -> None:
        if rk["key"] == "R-ref" and r["hash"] != REFERENCE_HASH:
            raise SystemExit(f"STOP: reference hash {r['hash']} != {REFERENCE_HASH}")
        if rk["role"] == "reused" and r["hash"] != self.rec[rk["run_no_9"]]:
            raise SystemExit(f"STOP: reused run {rk['key']} hash {r['hash']} != recorded {self.rec[rk['run_no_9']]}")

    def mixed_bars(self) -> dict:
        """S4 precondition from the finished R-ref run."""
        c = pd.read_parquet(out_dir(self.snapshot) / "R-ref" / "candidates.parquet")
        return s4(c)

    def run_phase(self, phase: str) -> int:
        out = out_dir(self.snapshot)
        out.mkdir(parents=True, exist_ok=True)
        pick = {"ref": lambda k: k["key"] == "R-ref",
                "reused": lambda k: k["role"] == "reused",
                "exit": lambda k: k["role"] == "exit-2x",
                "order": lambda k: k["role"].startswith("order") or k["role"] == "random-order",
                "desc": lambda k: k["role"].startswith("descriptive")}[phase]
        if phase in ("order",):
            m = self.mixed_bars()
            if m["mixed_bars"] < MIN_MIXED_BARS:
                raise SystemExit(f"precondition not met: {m['mixed_bars']} mixed bars < {MIN_MIXED_BARS}; no ordering runs")
        fin = done(out)
        n = 0
        with (out / "driver_log.jsonl").open("a") as log:
            for rk in run_keys(True):
                if not pick(rk) or rk["key"] in fin:
                    continue
                r = self.run_one(rk, out)
                n += 1
                self.check(rk, r)
                log.write(json.dumps(r) + "\n")
                log.flush()
                print(f"{rk['key']} {r['seconds']}s {r['hash'][:10]}", flush=True)
        print(f"phase {phase}: {n} runs; saved {len(done(out))}", flush=True)
        return 0


def s4(c: pd.DataFrame) -> dict:
    """Same-bar contests (pr-0.5 §2 S4): fill bars with >= 2 candidates; mixed bars = at least one candidate skipped for
    cash and at least one other accepted (the only bars where ordering can matter)."""
    g = c.groupby("ep")
    n = g.size()
    contested = n[n >= 2].index
    acc = g["status"].apply(lambda s: bool((s == 1).any()))
    cash = g["status"].apply(lambda s: bool((s == 2).any()))
    mixed = n.index[(acc & cash).to_numpy()]
    mixed = mixed[np.isin(mixed, contested)]
    return {"fill_bars_with_candidates": int(len(n)), "contested_bars": int(len(contested)),
            "candidates_in_contested_bars": int(n[contested].sum()), "mixed_bars": int(len(mixed)),
            "candidates_in_mixed_bars": int(n[mixed].sum()),
            "skipped_cash_in_mixed_bars": int(((c["status"] == 2) & c["ep"].isin(mixed)).sum()),
            "precondition_min_mixed_bars": MIN_MIXED_BARS, "precondition_met": bool(len(mixed) >= MIN_MIXED_BARS)}
