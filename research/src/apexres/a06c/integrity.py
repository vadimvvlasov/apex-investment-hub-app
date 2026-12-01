"""pr-0.4 §4 integrity checks for the new feature / selection code and the filtered runs. Failure stops the task."""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from ..data import DEV_END, load_panel
from ..paths import SNAPSHOTS
from ..runner import Ctx, Engine
from . import CHARS, HYPOTHESES, REFERENCE_HASH, SNAPSHOT_ID, partb
from .runs import out_dir, run_keys
from .selection import to_daily

N_DATES, N_INSTR, SAMPLE_SEED = 20, 50, 20261203


def truncation_features(eng: Engine, inp: partb.Inputs) -> dict:
    """For 20 seeded decision dates: reload the panel cut at the date, recompute C1-C5, the scored set and the H1-H6
    selected sets from scratch, and require equality with the full-data values (all dates <= cut; the reported sample
    is 50 seeded instruments per date, the comparison covers every instrument)."""
    ctx = eng.context("split+dividend")
    rng = np.random.default_rng(SAMPLE_SEED)
    js = np.sort(rng.choice(np.arange(inp.first_dec, inp.last_dec + 1), size=N_DATES, replace=False))
    res = {"dates": {}, "ok": True, "seed": SAMPLE_SEED, "n_dates": N_DATES, "n_instruments_sampled": N_INSTR}
    names = np.array(ctx.p.tickers)
    for j in js:
        cut = ctx.mo.periods[j].end_time.normalize()  # period end: the month bar is complete at the cut
        pt = load_panel(eng.snapshot_dir, "split+dividend", end=cut, check_hash=False)
        assert pt.tickers == ctx.p.tickers
        ct = Ctx(pt)
        it = partb.Inputs(ct)
        n = len(pt.dates)
        jj = j + 1
        r = {}
        for c in CHARS:
            r[c] = bool(np.array_equal(inp.feat[c][:, :jj], it.feat[c][:, :jj], equal_nan=True))
        r["scored"] = bool(np.array_equal(inp.scored[:, :jj], it.scored[:, :jj]))
        for h in HYPOTHESES:
            r[f"sel_{h}"] = bool(np.array_equal(inp.sets[h][:, :jj], it.sets[h][:, :jj]))
            full_d = to_daily(inp.sets[h][:, :jj], ctx.mo.end_pos[:jj], ctx.T)[:, :n]
            cut_d = to_daily(it.sets[h][:, :jj], ct.mo.end_pos[:jj], ct.T)
            r[f"daily_mask_{h}"] = bool(np.array_equal(full_d, cut_d))
        samp = np.sort(rng.choice(len(names), size=N_INSTR, replace=False))
        r["sample_equal_C1_to_C5"] = all(bool(np.array_equal(inp.feat[c][samp, j], it.feat[c][samp, j], equal_nan=True)) for c in CHARS)
        res["dates"][str(ctx.mo.end_dates[j].date())] = r
        res["ok"] &= all(r.values())
    return res


def trades_checks(eng: Engine, ctx: Ctx, inp: partb.Inputs) -> dict:
    """No same-close fill (every entry bar after the decision bar, fill inside the entry bar's range, never the prior close),
    one adjustment mode, and the filter is respected: each filtered trade's instrument is in the selected set at the most
    recent completed month-end <= its signal bar."""
    rd = out_dir()
    p = ctx.p
    out = {}
    ok_all = True
    for k in ["A-ref", "A-gross"] + [f"B-filt-{h}" for h in HYPOTHESES] + [f"B-cost-{h}" for h in HYPOTHESES]:
        tr = pd.read_parquet(rd / k / "trades.parquet")
        man = json.loads((rd / k / "manifest.json").read_text())
        tk, ep, sb, fill = tr["tk"].to_numpy(), tr["ep"].to_numpy(), tr["sb"].to_numpy(), tr["fill"].to_numpy()
        r = {"trades": int(len(tr)), "entry_after_decision_bar": bool(np.all(ep > sb)),
             "fill_inside_entry_bar_range": bool(np.all((fill >= p.L[tk, ep] - 1e-9) & (fill <= p.H[tk, ep] + 1e-9))),
             "no_same_close_fill": bool(np.all(~((ep == sb) & (fill == p.C[tk, np.maximum(ep - 1, 0)])))),
             "adjustment_mode_split_dividend": man["adjustment_mode"] == "split+dividend",
             "protocol_version_pr_0_4": man["protocol_version"] == "pr-0.4", "holdout_not_opened": man["periods"]["holdout"].startswith("NOT OPENED"),
             "dirty_flag": bool(man["code_version"]["dirty"])}
        if k.startswith("B-"):
            h = man["a06c"]["hypothesis_id"]
            mask = to_daily(inp.sets[h], ctx.mo.end_pos, ctx.T)
            r["filter_respected"] = bool(np.all(mask[tk, sb]))
        r["ok"] = all(v for kk, v in r.items() if kk not in ("trades", "dirty_flag"))
        ok_all &= r["ok"]
        out[k] = r
    return {"runs": out, "ok": bool(ok_all)}


def hash_checks() -> dict:
    rd = out_dir()
    h = {k["key"]: json.loads((rd / k["key"] / "manifest.json").read_text())["output_hash"] for k in run_keys()}
    d = {"A-ref_equals_reference": h["A-ref"] == REFERENCE_HASH, "A-repeat_equals_A-ref": h["A-repeat"] == h["A-ref"],
         "filtered_repeat_equal": {x: h[f"B-rep-{x}"] == h[f"B-filt-{x}"] for x in HYPOTHESES}, "hashes": {k: h[k] for k in h if not k.startswith("B-rand")}}
    d["ok"] = d["A-ref_equals_reference"] and d["A-repeat_equals_A-ref"] and all(d["filtered_repeat_equal"].values())
    return d


def main(out: str) -> int:
    t0 = time.time()
    eng = Engine(SNAPSHOTS / SNAPSHOT_ID)
    ctx = eng.context("split+dividend")
    inp = partb.Inputs(ctx)
    res = {"snapshot": SNAPSHOT_ID, "snapshot_hash_verified_at_engine_start": True}
    res["hashes"] = hash_checks()
    res["truncation_features_and_selection"] = truncation_features(eng, inp)
    res["trades"] = trades_checks(eng, ctx, inp)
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
    res["last_monthly_bar_used"] = str(ctx.mo.end_dates[-1].date())
    res["completed_bars_only"] = bool(ctx.mo.periods[-1].end_time.normalize() <= DEV_END)
    res["seconds"] = round(time.time() - t0, 1)
    res["ok"] = bool(res["hashes"]["ok"] and res["truncation_features_and_selection"]["ok"] and res["trades"]["ok"] and res["holdout_not_loaded"]
                     and res["holdout_guard"].startswith("ok") and res["completed_bars_only"])
    Path(out).write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: (v if k not in ("hashes", "trades", "truncation_features_and_selection") else v["ok"]) for k, v in res.items()}, indent=1, default=str))
    return 0 if res["ok"] else 1
