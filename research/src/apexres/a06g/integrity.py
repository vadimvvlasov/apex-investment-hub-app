"""pr-0.6 §4 integrity checks for the A0.6g runs. Failure stops the task."""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from ..data import DEV_END, load_panel
from ..paths import SNAPSHOTS
from ..runner import Engine
from . import (
    ARMS,
    PO_APPROVAL_REF,
    PROTOCOL_VERSION,
    REFERENCE_HASH,
    REUSED,
    SNAPSHOT_ID,
    UPPER_BOUND,
    control,
    rebuild,
)
from .runs import out_dir, recorded_hashes, run_keys, upper_bound

POOL_COLS = ["tk", "leg", "ep", "sb", "fill", "st0", "xp", "xpx", "rsn"]
LEG_VALUES = (0.5, 1.0, 2.0)  # pr-0.3 §3.8 risk_per_leg_pct values


def hash_checks() -> dict:
    rd = out_dir()
    ks = run_keys()
    h = {k["key"]: json.loads((rd / k["key"] / "manifest.json").read_text())["output_hash"] for k in ks}
    rec = recorded_hashes()
    d = {"R-ref_equals_reference": h["R-ref"] == REFERENCE_HASH, "reused_equal_recorded": {k: h[k] == rec[k] for k in REUSED},
         "repeats_equal": {k["key"]: h[k["key"]] == h[k["repeat_of"]] for k in ks if k.get("repeat_of")}}
    d["ok"] = d["R-ref_equals_reference"] and all(d["reused_equal_recorded"].values()) and all(d["repeats_equal"].values())
    return d


def pool_check() -> dict:
    rd = out_dir()
    pools = {k: pd.read_parquet(rd / k / "candidates.parquet")[POOL_COLS] for k in ("R-ref", "G-1x-H-G1", "G-1x-H-G2")}
    base = pools["R-ref"]
    same = {k: bool(p.equals(base)) for k, p in pools.items()}
    return {"count": int(len(base)), "identical": same, "ok": bool(len(base) == 1528 and all(same.values()))}


def subset_checks() -> dict:
    """Every subset has exactly n_arm distinct candidates drawn from the arm's pool; seeds recorded and reproduce the draw."""
    rd = out_dir()
    out, ok = {}, True
    for h, (_, _, ai) in ARMS.items():
        pool = pd.read_parquet(rd / f"G-1x-{h}" / "candidates.parquet")[POOL_COLS]
        n_arm = int(len(pd.read_parquet(rd / f"G-1x-{h}" / "trades.parquet")))
        bad, fills = [], []
        for d in range(100):
            k = f"C-sub-{h}-{d:03d}"
            c = pd.read_parquet(rd / k / "candidates.parquet")
            man = json.loads((rd / k / "manifest.json").read_text())["a06g"]
            idx = control.draw(len(pool), n_arm, d, ai)
            good = (len(c) == n_arm and len(set(idx.tolist())) == n_arm and c[POOL_COLS].reset_index(drop=True).equals(pool.iloc[idx].reset_index(drop=True))
                    and man["seed_sequence"] == control.seed_sequence(d, ai) and man["n_arm"] == n_arm and man["n_pool"] == n_arm)  # manifest n_pool = number of replayed candidates (the subset), see report limitations
            if not good:
                bad.append(k)
            fills.append(int((c["status"] == 1).sum()))
        out[h] = {"n_arm": n_arm, "draws": 100, "bad": bad, "fills_min": min(fills), "fills_max": max(fills), "draws_with_fewer_fills_than_n_arm": int(sum(f < n_arm for f in fills))}
        ok &= not bad
    out["ok"] = bool(ok)
    return out


def trades_checks(ctx) -> dict:
    rd, p = out_dir(), ctx.p
    out, ok_all, commits = {}, True, set()
    for k in run_keys():
        key = k["key"]
        tr = pd.read_parquet(rd / key / "trades.parquet")
        man = json.loads((rd / key / "manifest.json").read_text())
        a = man["a06g"]
        tk, ep, sb, fill = tr["tk"].to_numpy(), tr["ep"].to_numpy(), tr["sb"].to_numpy(), tr["fill"].to_numpy()
        par = man["parameter_set"]
        inv = np.load(rd / key / "invested.npy")[ctx.t0:]
        r = {"trades": int(len(tr)), "entry_after_decision_bar": bool(np.all(ep > sb)),
             "fill_inside_entry_bar_range": bool(np.all((fill >= p.L[tk, ep] - 1e-9) & (fill <= p.H[tk, ep] + 1e-9))),
             "no_same_close_fill": bool(np.all(~((ep == sb) & (fill == p.C[tk, np.maximum(ep - 1, 0)])))),
             "adjustment_mode_split_dividend": man["adjustment_mode"] == "split+dividend",
             "protocol_version_pr_0_6": man["protocol_version"] == PROTOCOL_VERSION,
             "po_approval_ref_cited": a["po_approval_ref"] == PO_APPROVAL_REF and man["po_approval_ref"] == PO_APPROVAL_REF,
             "label_research": man["label"].startswith("RESEARCH") and a["label_u0"].startswith("RESEARCH"),
             "upper_bound_label_where_required": (a["label_upper_bound"] == UPPER_BOUND) == upper_bound(k),
             "holdout_not_opened": man["periods"]["holdout"].startswith("NOT OPENED"),
             "no_trade_from_2018": bool(np.all(p.dates[ep] <= DEV_END)),
             "valid_combination": bool(par["leg_risk"] in LEG_VALUES and par["leg_risk"] <= par["camp_risk"] and par["port_risk"] in (10.0, 20.0)
                                       and par["daily_risk"] == 4.0 and par["addon"] == "none" and par["cost_mult"] in (1.0, 2.0)),
             "no_leverage_invested_le_equity": bool(np.nanmax(inv) <= 1.0 + 1e-9) if key != "D-relaxed" else None,
             "max_share_invested": float(np.nanmax(inv)), "dirty": bool(man["code_version"]["dirty"])}
        commits.add(man["code_version"]["commit"])
        r["ok"] = all(v for kk, v in r.items() if kk not in ("trades", "dirty", "max_share_invested", "no_leverage_invested_le_equity")) and r["no_leverage_invested_le_equity"] is not False
        ok_all &= r["ok"]
        out[key] = r
    return {"runs": out, "ok": bool(ok_all), "commits": sorted(commits), "any_dirty": any(v["dirty"] for v in out.values())}


def rebuild_check(ctx) -> dict:
    rd = out_dir()
    res = {}
    for k in ("R-ref", "G-1x-H-G1", "G-1x-H-G2", "R-ref-2x", "G-2x-H-G1", "G-2x-H-G2"):
        tr = pd.read_parquet(rd / k / "trades.parquet")
        man = json.loads((rd / k / "manifest.json").read_text())
        eq = np.load(rd / k / "equity.npy")
        rb = rebuild.rebuild_equity(tr, ctx.p.C, ctx.T, ctx.t0, float(man["cost_multiplier"]))
        ok = np.isfinite(eq)
        res[k] = float(np.max(np.abs(rb[ok] - eq[ok])))
    return {"max_abs_error_by_run": res, "ok": bool(max(res.values()) < 1e-3)}


def main(out: str) -> int:
    t0 = time.time()
    eng = Engine(SNAPSHOTS / SNAPSHOT_ID)
    ctx = eng.context("split+dividend")
    res = {"snapshot": SNAPSHOT_ID, "snapshot_hash_verified_at_engine_start": True, "n_runs": len(run_keys())}
    res["hashes"] = hash_checks()
    res["same_candidate_pool"] = pool_check()
    res["subset_draws"] = subset_checks()
    res["trades"] = trades_checks(ctx)
    res["log_rebuild_equals_stored_equity"] = rebuild_check(ctx)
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
    res["seconds"] = round(time.time() - t0, 1)
    res["ok"] = bool(res["hashes"]["ok"] and res["same_candidate_pool"]["ok"] and res["subset_draws"]["ok"] and res["trades"]["ok"]
                     and res["log_rebuild_equals_stored_equity"]["ok"] and res["holdout_not_loaded"] and res["holdout_guard"].startswith("ok"))
    Path(out).write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: (v if not isinstance(v, dict) else v.get("ok")) for k, v in res.items()}, indent=1, default=str))
    return 0 if res["ok"] else 1
