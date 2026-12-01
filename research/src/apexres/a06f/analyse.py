"""Analysis of the finished pr-0.5 run set: tie-out, tables E1-E6 / S1-S6, hypotheses H-F1..H-F7 with BH / BY / Bonferroni,
controls, strategy-level metrics, deflated Sharpe. Writes JSON + CSV into docs/parameter-research/results/a0.6f/."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from ..a06c import attribution, stats
from ..a06c.analyse import load_run, summarize
from ..paths import RUNS, SNAPSHOTS
from ..runner import Engine, _jsonable
from . import (
    EXIT_H,
    HYPS,
    N_BOOT,
    N_DRAWS,
    N_HYPOTHESES,
    N_PRIMARY_TESTS,
    ORDER_H,
    REFERENCE_HASH,
    REUSED,
    SEED_BOOT,
    SNAPSHOT_ID,
    hyp,
    keys,
    tables,
)
from .runs import RECORDED_INDEX, out_dir, recorded_hashes, run_keys


def _m(r: dict) -> dict:
    return r["metrics"]["windows"]["dev"]["net"]


def tie_out(ref: dict, ctx) -> pd.DataFrame:
    tr, sig = ref["trades"], ref["metrics"]["signals"]
    mfe = tables.e1(tr)
    gb = float(mfe.loc[mfe["exit_type"] == "all trades", "share_of_mfe_given_back"].iloc[0])
    eod_share = float(tr.loc[tr["rsn"] == 5, "pnl"].sum() / tr["pnl"].sum())
    conc = attribution.concentration(tr, ctx.p.tickers)
    rows = [("filled trades", 586, int(len(tr))), ("entry candidates", 1528, int(sig["candidate_trades"])),
            ("skipped for cash", 939, int(sig["skipped_cash"])), ("skipped by risk caps", 3, int(sig["skipped_caps"])),
            ("share of MFE given back (about 93 %)", 93, round(100 * gb)), ("end-of-data positions", 10, int((tr["rsn"] == 5).sum())),
            ("end-of-data share of net P&L (62 %)", 62, round(100 * eod_share)),
            ("top-5 instruments share of net P&L % (84.5)", 84.5, round(100 * conc["top5_share"], 1))]
    return pd.DataFrame([{"item": a, "#20 Part A": b, "this run (R-ref)": c, "match": bool(b == c)} for a, b, c in rows])


def _daily_ret(eq, t0):
    w = eq[t0 - 1:] if np.isfinite(eq[t0 - 1]) else np.r_[1_000_000.0, eq[t0:]]
    return w[1:] / w[:-1] - 1.0


def main(out: str) -> int:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rd = out_dir()
    ordering = (rd / "O-1x-H-F5" / "metrics.json").exists()
    keys_ = run_keys(ordering)
    missing = [k["key"] for k in keys_ if not (rd / k["key"] / "metrics.json").exists()]
    if missing:
        raise SystemExit(f"runs missing: {len(missing)} e.g. {missing[:3]}")
    eng = Engine(SNAPSHOTS / SNAPSHOT_ID)
    ctx = eng.context("split+dividend")
    dates = ctx.p.dates
    R = {k["key"]: load_run(rd / k["key"]) for k in keys_}
    # candidates are stored next to the trades
    for k in R:
        R[k]["cand"] = pd.read_parquet(rd / k / "candidates.parquet")
    hashes = {k: R[k]["manifest"]["output_hash"] for k in R}
    rec = recorded_hashes()
    res: dict = {"label": "RESEARCH — optimistic, survivorship-biased; not product data (U0 = current S&P 500 + S&P MidCap 400 constituents)",
                 "protocol": "pr-0.5", "n_runs": len(keys_), "cap": 125 if ordering else 16, "ordering_runs_executed": bool(ordering),
                 "n_hypotheses": N_HYPOTHESES, "n_primary_tests": N_PRIMARY_TESTS}
    res["hash_checks"] = {
        "R-ref_equals_reference": hashes["R-ref"] == REFERENCE_HASH,
        "reused_equal_recorded_9": {k: hashes[k] == rec[v[0]] for k, v in REUSED.items()},
        "repeats_equal": {k["key"]: hashes[k["key"]] == hashes[k["repeat_of"]] for k in keys_ if k.get("repeat_of")},
        "hashes": {k: v for k, v in hashes.items() if not k.startswith("O-rand")}}
    ref = R["R-ref"]
    # ---- tie-out and tables
    tie = tie_out(ref, ctx)
    res["tie_out"] = tie.to_dict("records")
    tie.to_csv(out / "A_tie_out.csv", index=False)
    idx9 = pd.read_csv(RECORDED_INDEX)
    t = {"E1_mfe_mae_by_exit_type": tables.e1(ref["trades"]), "E2_stop_distance_vs_loss": tables.e2(ref["trades"]),
         "E3_holding_period": tables.e3(ref["trades"]), "E4_mfe_profile": tables.e4(ref["trades"])}
    e5a, e5b = tables.e5(ref["trades"], ctx)
    t["E5_end_of_data"], t["E5_end_of_data_positions"] = e5a, e5b
    t["E6_alternative_exit_models_9_block_X"] = tables.e6(RUNS / SNAPSHOT_ID, idx9)
    c = ref["cand"]
    for nm, df in tables.s1(c).items():
        t[f"S1_when_skips_arose_{nm}"] = df
    t["S2_skipped_vs_filled_signal_bar"] = tables.s2(c)
    t["S3_counterfactual_skipped_not_realised"] = tables.s3(c)
    s4 = tables.s4(c)
    t["S4_same_bar_contests"] = pd.DataFrame([s4])
    res["S4"] = s4
    # ---- strategy-level summaries
    def summ(k):
        R[k]["manifest"].setdefault("a06c", {"mask_true_share_of_dev_days": None})  # summarize() is shared with A0.6c
        s = summarize(R[k])
        s.pop("mask_share", None)
        s["key"] = k
        return s
    exit_keys = {"reference": "R-ref", **{h: f"X-1x-{h}" for h in EXIT_H}}
    ord_keys = {h: f"O-1x-{h}" for h in ORDER_H} if ordering else {}
    S = {lab: summ(k) for lab, k in {**exit_keys, **ord_keys}.items()}
    S["reference_2x"] = summ("R-ref-2x")
    for h in EXIT_H:
        S[f"{h}_2x"] = summ(f"X-2x-{h}")
    if ordering:
        for h in ORDER_H:
            S[f"{h}_2x"] = summ(f"O-2x-{h}")
    for kk in ("relaxed", "oracle-best", "oracle-worst"):
        S[f"D-{kk}"] = summ(f"D-{kk}")
    ew = ref["metrics"]["windows"]["dev"]["net"]["vs_ew_u0"]["bench_cagr"]
    res["equal_weight_u0_cagr"] = ew
    res["strategies"] = S
    pd.DataFrame(S).T.to_csv(out / "H_strategies.csv")
    # ---- random-order control
    rnd = {}
    if ordering:
        vals = {"o1_expectancy_r": [], "net_cagr": [], "cagr_over_maxdd": [], "trades": []}
        for d in range(N_DRAWS):
            r = R[f"O-rand-{d:03d}"]
            vals["o1_expectancy_r"].append(float(r["trades"]["r_mult"].mean()))
            m = _m(r)
            vals["net_cagr"].append(m.get("cagr"))
            vals["cagr_over_maxdd"].append(m.get("cagr_over_maxdd"))
            vals["trades"].append(len(r["trades"]))
        for k, v in vals.items():
            a = np.array([x if x is not None else np.nan for x in v], float)
            f = a[np.isfinite(a)]
            rnd[k] = {"n": int(len(f)), "mean": float(f.mean()), "p5": float(np.percentile(f, 5)), "p50": float(np.percentile(f, 50)),
                      "p95": float(np.percentile(f, 95)), "min": float(f.min()), "max": float(f.max()), "values": a.tolist()}
        res["random_order_control"] = {k: {kk: vv for kk, vv in d.items() if kk != "values"} for k, d in rnd.items()}
    # ---- hypotheses
    H, p_raw = {}, {}
    ref_tr, ref2_tr = ref["trades"], R["R-ref-2x"]["trades"]
    for h in HYPS:
        fam = "exit" if h in EXIT_H else "order"
        d: dict = {"family": fam}
        if fam == "order" and not ordering:
            d["insufficient_sample"] = True
            d["reason"] = f"S4 precondition not met ({s4['mixed_bars']} mixed bars < 30): no ordering run"
            H[h] = d
            continue
        a_key = f"X-1x-{h}" if fam == "exit" else f"O-1x-{h}"
        b_key = f"X-2x-{h}" if fam == "exit" else f"O-2x-{h}"
        alt, alt2 = R[a_key]["trades"], R[b_key]["trades"]
        d["trades_alt"], d["trades_ref"] = len(alt), len(ref_tr)
        d["O1_alt"], d["O1_ref"] = hyp.o1(alt), hyp.o1(ref_tr)
        d["O2_giveback_alt"], d["O2_giveback_ref"] = hyp.o2_giveback(alt), hyp.o2_giveback(ref_tr)
        d["top5_share_alt"], d["top5_share_ref"] = hyp.top5_share(alt), hyp.top5_share(ref_tr)
        d["concentrated_alt"] = bool(d["top5_share_alt"] is not None and d["top5_share_alt"] > 0.5)
        d["concentrated_ref"] = bool(d["top5_share_ref"] is not None and d["top5_share_ref"] > 0.5)
        if len(alt) < 30 or len(ref_tr) < 30:
            d["insufficient_sample"] = True
            d["reason"] = "an arm has < 30 trades"
            H[h] = d
            continue
        d["insufficient_sample"] = False
        bp = hyp.bootstrap_pair(alt, ref_tr, N_BOOT, SEED_BOOT)
        d.update(bp)
        d["O1_in_direction"] = bool(bp["O1_diff"] > 0)
        p_raw[f"{h}-O1"] = bp["O1_p"]
        if fam == "exit":
            d["O2_in_direction"] = bool(bp["O2_diff"] < 0)
            p_raw[f"{h}-O2"] = bp["O2_p"]
        else:
            va, vr = _m(R[a_key]).get("cagr_over_maxdd"), _m(R["R-ref"]).get("cagr_over_maxdd")
            d["O2_cagr_over_maxdd_alt"], d["O2_cagr_over_maxdd_ref"] = va, vr
            d["O2_in_direction"] = bool(va is not None and vr is not None and va > vr)
            arr = np.array(rnd["cagr_over_maxdd"]["values"], float)
            arr = arr[np.isfinite(arr)]
            d["O2_p"] = float((1 + np.sum(arr >= va)) / (len(arr) + 1)) if va is not None else None
            if d["O2_p"] is not None:
                p_raw[f"{h}-O2"] = d["O2_p"]
            o1v = np.array(rnd["o1_expectancy_r"]["values"], float)
            d["control_O1_p95"] = float(np.percentile(o1v, 95))
            d["control_e"] = bool(d["O1_alt"] > d["control_O1_p95"])
            d["O1_empirical_rank_p_vs_random_orders"] = float((1 + np.sum(o1v >= d["O1_alt"])) / (len(o1v) + 1))
            d["cagr_over_maxdd_in_direction_vs_random_p95"] = bool(va is not None and va > np.percentile(arr, 95))
        d["windows"] = hyp.window_signs(alt, ref_tr, dates, bp["O1_diff"])
        d["cost_2x"] = {"O1_alt": hyp.o1(alt2), "O1_ref": hyp.o1(ref2_tr), "O1_diff": hyp.o1(alt2) - hyp.o1(ref2_tr),
                        "trades_alt": len(alt2), "trades_ref": len(ref2_tr)}
        d["cost_2x"]["insufficient_sample"] = bool(len(alt2) < 30 or len(ref2_tr) < 30)
        d["cost_2x"]["same_sign"] = bool(np.sign(d["cost_2x"]["O1_diff"]) == np.sign(bp["O1_diff"]))
        d["sign_checks"] = hyp.sign_checks(alt, ref_tr, bp["O1_diff"])
        H[h] = d
    adj = hyp.adjust(p_raw)
    res["adjusted"] = adj
    for h, d in H.items():
        d["verdict"] = hyp.verdict(h, d, adj)
    res["hypotheses"] = H
    # ties / unknown keys of the ordering runs
    if ordering:
        sk = keys.SignalKeys(ctx)
        tc = {}
        for h, kid in ORDER_H.items():
            cc = R[f"O-1x-{h}"]["cand"]
            tc[h] = keys.tie_and_unknown_counts(cc["ep"].to_numpy(), keys.order_key(sk, kid, cc["tk"].to_numpy(), cc["sb"].to_numpy()))
        res["ordering_ties_unknown"] = tc
    # ---- S5 / S6 descriptive runs
    D = {}
    for kk in ("relaxed", "oracle-best", "oracle-worst"):
        r = R[f"D-{kk}"]
        m = _m(r)
        D[kk] = {"fills": int(len(r["trades"])), "net_cagr": m.get("cagr"), "max_drawdown": m.get("max_drawdown"),
                 "expectancy_r": m.get("expectancy_r"), "cagr_over_maxdd": m.get("cagr_over_maxdd"), "hash": hashes[f"D-{kk}"],
                 "skipped_cash": r["metrics"]["signals"]["skipped_cash"],
                 "label": ("RELAXED-CASH UPPER BOUND (descriptive; not a rule, not a hypothesis; cash constraint removed, no leverage claim)" if kk == "relaxed"
                           else "ORACLE-NOT-A-RULE (uses realised outcomes; bracket only; not achievable)")}
    D["reference"] = {"fills": int(len(ref_tr)), "net_cagr": _m(ref).get("cagr"), "max_drawdown": _m(ref).get("max_drawdown"),
                      "expectancy_r": _m(ref).get("expectancy_r"), "cagr_over_maxdd": _m(ref).get("cagr_over_maxdd"), "hash": hashes["R-ref"],
                      "skipped_cash": int(ref["metrics"]["signals"]["skipped_cash"]), "label": "reference"}
    res["S5_S6"] = D
    pd.DataFrame(D).T.to_csv(out / "S5_S6_relaxed_cash_and_oracle.csv")
    # ---- by year and regime, deflated Sharpe
    run_labels = {"reference": "R-ref", **{h: (f"X-1x-{h}" if h in EXIT_H else f"O-1x-{h}") for h in HYPS if (h in EXIT_H or ordering)}}
    yr, rg = [], []
    for lab, k in run_labels.items():
        y = attribution.year_table(ctx, R[k]["trades"], R[k]["eq"])
        g = attribution.regime_table(ctx, R[k]["trades"])
        y.insert(0, "run", lab)
        g.insert(0, "run", lab)
        yr.append(y)
        rg.append(g)
    pd.concat(yr).to_csv(out / "H_strategy_by_year.csv", index=False)
    pd.concat(rg).to_csv(out / "H_strategy_by_regime.csv", index=False)
    rets = {lab: _daily_ret(R[k]["eq"], ctx.t0) for lab, k in run_labels.items()}
    sr = {lab: float(v.mean() / v.std(ddof=1)) for lab, v in rets.items()}
    res["deflated_sharpe"] = {lab: stats.deflated_sharpe(rets[lab], np.array(list(sr.values())), len(sr)) for lab in rets}
    res["deflated_sharpe_note"] = (f"N_trials = {len(sr)} (reference + 4 exit alternatives + {len(sr) - 5} orderings); random-order draws are controls, not trials; "
                                   "dispersion from these runs only; #9 evaluated 755 configurations before.")
    # ---- tables to CSV
    for nm, df in t.items():
        df.to_csv(out / f"{nm}.csv", index=False)
    rows = []
    for h, d in H.items():
        v = d.get("verdict", {})
        rows.append({"hypothesis": h, "family": d["family"], "label": v.get("label"), "O1_alt": d.get("O1_alt"), "O1_ref": d.get("O1_ref"),
                     "O1_diff": d.get("O1_diff"), "O1_ci95_low": (d.get("O1_ci95") or [None, None])[0], "O1_ci95_high": (d.get("O1_ci95") or [None, None])[1],
                     "O1_p_raw": d.get("O1_p"), "O1_p_BH": v.get("O1_BH"), "O1_p_BY": v.get("O1_BY"), "O1_p_Bonferroni": v.get("O1_Bonferroni"),
                     "O2_p_raw": d.get("O2_p"), "O2_in_direction": d.get("O2_in_direction"),
                     "windows_same_sign": (d.get("windows") or {}).get("same_sign"), "windows_evaluable": (d.get("windows") or {}).get("evaluable"),
                     "cost_2x_same_sign": (d.get("cost_2x") or {}).get("same_sign"), "e_control": v.get("e_control")})
    pd.DataFrame(rows).to_csv(out / "H_tests.csv", index=False)
    wr = []
    for h, d in H.items():
        for w in (d.get("windows") or {}).get("windows", []):
            wr.append({"hypothesis": h, **w})
    pd.DataFrame(wr).to_csv(out / "H_windows.csv", index=False)
    (out / "analysis.json").write_text(json.dumps(_jsonable(res), indent=1, default=str))
    print("analysis written:", out)
    return 0
