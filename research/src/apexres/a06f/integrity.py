"""pr-0.5 §4 integrity checks for the A0.6f runs. Failure stops the task."""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from ..data import DEV_END, load_panel
from ..paths import SNAPSHOTS
from ..runner import Ctx, Engine
from . import EXIT_H, ORDER_H, PROTOCOL_VERSION, REFERENCE_HASH, REUSED, SAMPLE_SEED, SNAPSHOT_ID, keys
from .runs import out_dir, recorded_hashes, run_keys

N_DATES, N_INSTR = 20, 50


def hash_checks(ordering: bool) -> dict:
    rd = out_dir()
    ks = run_keys(ordering)
    h = {k["key"]: json.loads((rd / k["key"] / "manifest.json").read_text())["output_hash"] for k in ks}
    rec = recorded_hashes()
    d = {"R-ref_equals_reference": h["R-ref"] == REFERENCE_HASH,
         "reused_equal_recorded_9": {k: h[k] == rec[v[0]] for k, v in REUSED.items()},
         "repeats_equal": {k["key"]: h[k["key"]] == h[k["repeat_of"]] for k in ks if k.get("repeat_of")}}
    d["ok"] = d["R-ref_equals_reference"] and all(d["reused_equal_recorded_9"].values()) and all(d["repeats_equal"].values())
    return d


def truncation_keys(eng: Engine, ctx: Ctx, sk: keys.SignalKeys, cand: pd.DataFrame) -> dict:
    """For 20 seeded signal bars: reload the panel cut at that bar, recompute the ordering keys from scratch and require
    equality with the full-data values for the candidates of that bar and for 50 seeded instruments (pr-0.5 §4)."""
    rng = np.random.default_rng(SAMPLE_SEED)
    sbs = np.sort(rng.choice(np.unique(cand["sb"].to_numpy()), size=N_DATES, replace=False))
    res = {"ok": True, "seed": SAMPLE_SEED, "n_dates": N_DATES, "n_instruments_sampled": N_INSTR, "dates": {}}
    for sb in sbs:
        cut = ctx.p.dates[sb]
        pt = load_panel(eng.snapshot_dir, "split+dividend", end=cut, check_hash=False)
        assert pt.tickers == ctx.p.tickers
        skt = keys.SignalKeys(Ctx(pt))
        tk = np.unique(np.r_[cand.loc[cand["sb"] == sb, "tk"].to_numpy(), rng.choice(ctx.p.n, size=N_INSTR, replace=False)])
        bars = np.full(len(tk), sb)
        r = {}
        for name in ORDER_H.values():
            a, b = sk.score(name, tk, bars), skt.score(name, tk, bars)
            r[name] = bool(np.array_equal(a, b, equal_nan=True))
            ka, kb = keys.order_key(sk, name, tk, bars), keys.order_key(skt, name, tk, bars)
            r[name + "_ordering"] = bool(np.array_equal(np.argsort(ka, kind="stable"), np.argsort(kb, kind="stable")))
        res["dates"][str(cut.date())] = r
        res["ok"] &= all(r.values())
    return res


def trades_checks(ctx: Ctx, ordering: bool) -> dict:
    rd, p = out_dir(), ctx.p
    out, ok_all = {}, True
    for k in run_keys(ordering):
        tr = pd.read_parquet(rd / k["key"] / "trades.parquet")
        man = json.loads((rd / k["key"] / "manifest.json").read_text())
        tk, ep, sb, fill = tr["tk"].to_numpy(), tr["ep"].to_numpy(), tr["sb"].to_numpy(), tr["fill"].to_numpy()
        a = man["a06f"]
        r = {"trades": int(len(tr)), "entry_after_decision_bar": bool(np.all(ep > sb)),
             "fill_inside_entry_bar_range": bool(np.all((fill >= p.L[tk, ep] - 1e-9) & (fill <= p.H[tk, ep] + 1e-9))),
             "no_same_close_fill": bool(np.all(~((ep == sb) & (fill == p.C[tk, np.maximum(ep - 1, 0)])))),
             "adjustment_mode_split_dividend": man["adjustment_mode"] == "split+dividend",
             "protocol_version_pr_0_5": man["protocol_version"] == PROTOCOL_VERSION,
             "po_approval_ref_cited": a["po_approval_ref"].endswith("issuecomment-7304098951") and man["po_approval_ref"] == a["po_approval_ref"],
             "label_research": man["label"].startswith("RESEARCH"), "holdout_not_opened": man["periods"]["holdout"].startswith("NOT OPENED"),
             "no_trade_from_2018": bool(np.all(p.dates[ep] <= DEV_END)),
             "dirty_flag": bool(man["code_version"]["dirty"])}
        if a["run_role"] in ("order", "order-repeat", "order-2x"):
            r["hypothesis_key_not_oracle"] = a["ordering_key_id"] in ORDER_H.values() and a["order_label"] is None
        if a["run_role"].startswith("descriptive") and a["ordering_key_id"] and a["ordering_key_id"].startswith("oracle"):
            r["oracle_label_in_manifest"] = a["order_label"] == "ORACLE-NOT-A-RULE"
        r["ok"] = all(v for kk, v in r.items() if kk not in ("trades", "dirty_flag"))
        ok_all &= r["ok"]
        out[k["key"]] = r
    return {"runs": out, "ok": bool(ok_all)}


def main(out: str) -> int:
    t0 = time.time()
    rd = out_dir()
    ordering = (rd / "O-1x-H-F5" / "metrics.json").exists()
    eng = Engine(SNAPSHOTS / SNAPSHOT_ID)
    ctx = eng.context("split+dividend")
    sk = keys.SignalKeys(ctx)
    cand = pd.read_parquet(rd / "R-ref" / "candidates.parquet")
    res = {"snapshot": SNAPSHOT_ID, "snapshot_hash_verified_at_engine_start": True, "ordering_runs": ordering,
           "n_runs": len(run_keys(ordering))}
    res["hashes"] = hash_checks(ordering)
    res["truncation_ordering_keys"] = truncation_keys(eng, ctx, sk, cand)
    res["trades"] = trades_checks(ctx, ordering)
    res["panel_end"] = str(ctx.p.dates[-1].date())
    res["holdout_not_loaded"] = bool(ctx.p.dates[-1] <= DEV_END)
    try:
        # non-existent path: if the guard ever regressed, the call fails on the missing file and no data is read
        load_panel(SNAPSHOTS / "__guard_probe_does_not_exist__", "split+dividend", end=DEV_END + pd.Timedelta(days=1), check_hash=False)
        res["holdout_guard"] = "FAIL: loading past dev end was allowed"
    except PermissionError:
        res["holdout_guard"] = "ok: loading past 2017-12-31 raises PermissionError"
    except OSError:
        res["holdout_guard"] = "FAIL: guard did not raise before touching the (non-existent) probe path"
    res["exit_hypotheses_in_family"] = list(EXIT_H)
    res["seconds"] = round(time.time() - t0, 1)
    res["ok"] = bool(res["hashes"]["ok"] and res["truncation_ordering_keys"]["ok"] and res["trades"]["ok"]
                     and res["holdout_not_loaded"] and res["holdout_guard"].startswith("ok"))
    Path(out).write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: (v if k not in ("hashes", "trades", "truncation_ordering_keys") else v["ok"]) for k, v in res.items()}, indent=1, default=str))
    return 0 if res["ok"] else 1
