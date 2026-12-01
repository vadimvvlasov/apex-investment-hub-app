"""Analysis of the finished pr-0.6 run set: tie-out to #23, tables D1-D8, hypotheses H-G1 / H-G2 with BH / BY / Bonferroni (4 tests),
controls, strategy-level metrics, deflated Sharpe. Writes JSON + CSV into docs/parameter-research/results/a0.6g/."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from ..a06c import attribution, stats
from ..a06c.analyse import load_run, summarize
from ..data import DEV_END, DEV_START
from ..paths import RUNS, SNAPSHOTS
from ..runner import Engine, _jsonable
from . import (
    ARMS,
    CAP,
    HYPS,
    N_DRAWS,
    N_HYPOTHESES,
    N_PRIMARY_TESTS,
    N_TRIALS,
    REFERENCE_HASH,
    REUSED,
    SNAPSHOT_ID,
    U0_LABEL,
    hyp,
    rebuild,
    tables,
)
from .runs import IDX_9, out_dir, recorded_hashes, run_keys

MAIN = {"reference": "R-ref", "H-G1 (leg 0.5 %)": "G-1x-H-G1", "H-G2 (leg 2 %)": "G-1x-H-G2", "relaxed cash (#23)": "D-relaxed"}


def _daily_ret(eq, t0):
    w = eq[t0 - 1:] if np.isfinite(eq[t0 - 1]) else np.r_[1_000_000.0, eq[t0:]]
    return w[1:] / w[:-1] - 1.0


def load(rd: Path, key: str, full: bool) -> dict:
    r = load_run(rd / key)
    r["cand"] = pd.read_parquet(rd / key / "candidates.parquet")
    r["inv"], r["nopen"] = np.load(rd / key / "invested.npy"), np.load(rd / key / "nopen.npy")
    return r


def _m(r: dict) -> dict:
    return r["metrics"]["windows"]["dev"]["net"]


def tie_out(R: dict, bh: dict, ctx) -> pd.DataFrame:
    ref, rel = R["R-ref"], R["D-relaxed"]
    c = ref["cand"]
    sk = c[c["status"] == 2]
    n75 = int((sk["capital_invested_prev_close"] >= 0.75).sum())
    conc = attribution.concentration(ref["trades"], ctx.p.tickers)
    m, mr = _m(ref), _m(rel)
    rows = [("filled trades", 586, int(len(ref["trades"]))), ("entry candidates", 1528, int(ref["metrics"]["signals"]["candidate_trades"])),
            ("skipped for cash", 939, int((c["status"] == 2).sum())), ("skipped for cash at 75-100 % invested", 933, n75),
            ("skipped by risk caps", 3, int(((c["status"] == 3) | (c["status"] == 5)).sum())),
            ("relaxed-cash net CAGR %", 9.02, round(100 * mr["cagr"], 2)), ("relaxed-cash max drawdown %", -55.6, round(100 * mr["max_drawdown"], 1)),
            ("relaxed-cash hash prefix (5413e8f3...77265)", "5413e8f3...77265", rel["manifest"]["output_hash"][:8] + "..." + rel["manifest"]["output_hash"][-5:]),
            ("reference net CAGR %", 2.00, round(100 * m["cagr"], 2)), ("reference max drawdown %", -36.14, round(100 * m["max_drawdown"], 2)),
            ("top-5 instruments share of net P&L %", 84.5, round(100 * conc["top5_share"], 1)),
            ("buy-and-hold of U0 CAGR %", 18.09, round(100 * bh["cagr"], 2)), ("buy-and-hold of U0 max drawdown %", -53.56, round(100 * bh["max_drawdown"], 2))]
    return pd.DataFrame([{"item": a, "#23 / #9 figure": b, "this analysis": x, "match": bool(b == x)} for a, b, x in rows])


def _o1_of(tr: pd.DataFrame, ctx, a: int, b: int, cm: float = 1.0) -> dict:
    eq = rebuild.rebuild_equity(tr, ctx.p.C, ctx.T, ctx.t0, cm)
    return hyp.eq_stats(eq, a, b)


def main(out: str) -> int:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rd = out_dir()
    keys_ = run_keys()
    missing = [k["key"] for k in keys_ if not (rd / k["key"] / "metrics.json").exists()]
    if missing:
        raise SystemExit(f"runs missing: {len(missing)} e.g. {missing[:3]}")
    eng = Engine(SNAPSHOTS / SNAPSHOT_ID)
    ctx = eng.context("split+dividend")
    dates, T = ctx.p.dates, ctx.T
    a = max(dates.searchsorted(DEV_START), ctx.t0)
    b = min(dates.searchsorted(DEV_END, side="right") - 1, T - 1)
    main_keys = ["R-ref", "R-ref-2x", "G-1x-H-G1", "G-1x-H-G2", "D-relaxed", "G-2x-H-G1", "G-2x-H-G2"]
    R = {k: load(rd, k, True) for k in main_keys}
    hashes = {k["key"]: json.loads((rd / k["key"] / "manifest.json").read_text())["output_hash"] for k in keys_}
    rec = recorded_hashes()
    res: dict = {"label": U0_LABEL, "protocol": "pr-0.6", "n_runs": len(keys_), "cap": CAP, "n_hypotheses": N_HYPOTHESES,
                 "n_primary_tests": N_PRIMARY_TESTS, "random_subset_draws_per_arm": N_DRAWS, "n_trials_deflated_sharpe": N_TRIALS}
    res["hash_checks"] = {"R-ref_equals_reference": hashes["R-ref"] == REFERENCE_HASH,
                          "reused_equal_recorded": {k: hashes[k] == rec[k] for k in REUSED},
                          "repeats_equal": {k["key"]: hashes[k["key"]] == hashes[k["repeat_of"]] for k in keys_ if k.get("repeat_of")},
                          "hashes": {k: v for k, v in hashes.items() if not k.startswith("C-sub")}}
    res["candidate_pool_check"] = json.loads((rd / "candidate_pool_check.json").read_text())
    # ---- buy-and-hold of U0 and S&P 500 TR (context)
    be = ctx.bench_equity()
    bh = hyp.eq_stats(be["ew_u0"], a, b)
    sp = hyp.eq_stats(be["sp500_tr"], a, b) if "sp500_tr" in be and np.isfinite(be["sp500_tr"][a - 1:b + 1]).all() else None
    res["buy_and_hold_u0"], res["sp500_tr"] = bh, sp
    # ---- tie-out
    tie = tie_out(R, bh, ctx)
    res["tie_out"] = tie.to_dict("records")
    tie.to_csv(out / "A_tie_out.csv", index=False)
    # ---- descriptive tables
    for lab, k in MAIN.items():
        R[k]["dates"] = dates
    runs_ = {lab: {"eq": R[k]["eq"], "inv": R[k]["inv"], "nopen": R[k]["nopen"], "dates": dates} for lab, k in MAIN.items()}
    t1, t1y = tables.d1(runs_, dates, a, b)
    t2 = tables.d2(runs_, {"buy-and-hold of U0 (equal weight)": be["ew_u0"]}, a, b)
    ref_s, rel_s = hyp.eq_stats(R["R-ref"]["eq"], a, b), hyp.eq_stats(R["D-relaxed"]["eq"], a, b)
    t3 = tables.d3(ref_s, rel_s, bh, sp)
    curves = {"buy_and_hold_U0": be["ew_u0"], **({"sp500_tr": be["sp500_tr"]} if sp else {})}
    t4tot, t4y = tables.d4(curves, dates, a, b)
    cands = {lab: R[k]["cand"] for lab, k in MAIN.items()}
    heat = {lab: _m(R[k]).get("heat_max") for lab, k in MAIN.items()}
    t5 = tables.d5(cands, heat)
    t6 = tables.d6({lab: R[k]["trades"] for lab, k in MAIN.items()}, ctx.p.tickers)
    idx9 = pd.read_csv(IDX_9)
    t7 = tables.d7(RUNS / SNAPSHOT_ID, idx9)
    # ---- random-subset controls
    draws = {}
    for h in HYPS:
        vals = {"net_cagr": [], "max_drawdown": [], "cagr_over_abs_max_drawdown": [], "fills": [], "share_invested_mean": []}
        for d in range(N_DRAWS):
            r = load_run(rd / f"C-sub-{h}-{d:03d}")
            n = r["metrics"]["windows"]["dev"]["net"]
            vals["net_cagr"].append(n.get("cagr"))
            vals["max_drawdown"].append(n.get("max_drawdown"))
            vals["cagr_over_abs_max_drawdown"].append(n.get("cagr_over_maxdd"))
            vals["fills"].append(int(len(r["trades"])))
            vals["share_invested_mean"].append(n.get("exposure_capital_mean"))
        draws[h] = vals
    t8 = tables.d8({f"{h} ({ARMS[h][1]} %)": v for h, v in draws.items()})
    res["draws_below_n_arm_fills"] = {h: int(sum(f < len(R[f'G-1x-{h}']['trades']) for f in draws[h]["fills"])) for h in HYPS}
    # ---- hypotheses
    ref = R["R-ref"]
    ref_tr, ref2_tr = ref["trades"], R["R-ref-2x"]["trades"]
    o1_ref, o2_ref = _m(ref)["cagr_over_maxdd"], _m(ref)["cagr"]
    bh_cagr = bh["cagr"]
    H, p_raw = {}, {}
    # reference rebuild sanity (full log equals stored equity)
    rb_ref = rebuild.rebuild_equity(ref_tr, ctx.p.C, T, ctx.t0, 1.0)
    ok = np.isfinite(ref["eq"])
    res["rebuild_sanity_reference_max_abs_error"] = float(np.max(np.abs(rb_ref[ok] - ref["eq"][ok])))
    for h in HYPS:
        arm, arm2 = R[f"G-1x-{h}"], R[f"G-2x-{h}"]
        atr = arm["trades"]
        o1_arm, o2_arm = _m(arm)["cagr_over_maxdd"], _m(arm)["cagr"]
        d: dict = {"risk_per_leg_pct": ARMS[h][1], "trades_arm": int(len(atr)), "trades_ref": int(len(ref_tr)),
                   "O1_arm": o1_arm, "O1_ref": o1_ref, "O2_arm": o2_arm, "O2_ref": o2_ref, "max_dd_arm": _m(arm)["max_drawdown"], "max_dd_ref": _m(ref)["max_drawdown"],
                   "top5_share_arm": hyp.top_share(atr), "top5_share_ref": hyp.top_share(ref_tr),
                   "below_buy_and_hold_of_u0": bool(o2_arm < bh_cagr), "buy_and_hold_u0_cagr": bh_cagr, "buy_and_hold_u0_max_dd": bh["max_drawdown"]}
        d["concentrated_arm"] = bool(d["top5_share_arm"] is not None and d["top5_share_arm"] > 0.5)
        d["concentrated_ref"] = bool(d["top5_share_ref"] is not None and d["top5_share_ref"] > 0.5)
        if len(atr) < 30 or len(ref_tr) < 30 or o1_arm is None or o1_ref is None:
            d["insufficient_sample"] = True
            d["reason"] = "an arm has < 30 trades or O1 undefined"
            H[h] = d
            continue
        d["insufficient_sample"] = False
        dr = draws[h]
        d["O1_p"], d["O2_p"] = hyp.rank_p(o1_arm, dr["cagr_over_abs_max_drawdown"]), hyp.rank_p(o2_arm, dr["net_cagr"])
        p_raw[f"{h}-O1"], p_raw[f"{h}-O2"] = d["O1_p"], d["O2_p"]
        o1d = np.array([np.nan if x is None else x for x in dr["cagr_over_abs_max_drawdown"]], float)
        d["control_O1_p95"] = float(np.nanpercentile(o1d, 95))
        d["control_O1_mean"] = float(np.nanmean(o1d))
        d["control_e"] = bool(o1_arm > d["control_O1_p95"])
        full_sign = float(np.sign(o1_arm - o1_ref))
        d["O1_diff"], d["O2_diff"] = o1_arm - o1_ref, o2_arm - o2_ref
        d["windows"] = hyp.window_signs(arm["eq"], ref["eq"], atr, ref_tr, dates, ctx.t0, full_sign)
        o1a2, o1r2 = _m(arm2)["cagr_over_maxdd"], _m(R["R-ref-2x"])["cagr_over_maxdd"]
        d["cost_2x"] = hyp.sign_ok(o1a2, o1r2, full_sign, int(len(arm2["trades"])), int(len(ref2_tr)))
        d["cost_2x"].update(net_cagr_arm_2x=_m(arm2)["cagr"], net_cagr_ref_2x=_m(R["R-ref-2x"])["cagr"])
        # (f) end-of-data excluded and (g) top-1 / top-5 reference instruments removed, rebuilt from the logs (no cash re-simulation)
        sc = {}
        a_nf, r_nf = atr[atr["rsn"] != 5], ref_tr[ref_tr["rsn"] != 5]
        sc["eod_excluded"] = hyp.sign_ok(_o1_of(a_nf, ctx, a, b)["o1"], _o1_of(r_nf, ctx, a, b)["o1"], full_sign, len(a_nf), len(r_nf))
        for k in (1, 5):
            top = hyp.top_instruments(ref_tr, k)
            at, rt = atr[~atr["tk"].isin(top)], ref_tr[~ref_tr["tk"].isin(top)]
            sc[f"without_top{k}"] = hyp.sign_ok(_o1_of(at, ctx, a, b)["o1"], _o1_of(rt, ctx, a, b)["o1"], full_sign, len(at), len(rt))
        d["sign_checks"] = sc
        d["rebuild_all_trades"] = {"O1_arm_rebuilt": _o1_of(atr, ctx, a, b)["o1"], "O1_ref_rebuilt": _o1_of(ref_tr, ctx, a, b)["o1"]}
        H[h] = d
    adj = hyp.adjust(p_raw, 4)
    res["adjusted"] = adj
    for h, d in H.items():
        d["verdict"] = hyp.verdict(h, d, adj)
    res["hypotheses"] = H
    # ---- strategy-level metrics (reported, not optimised)
    def summ(k):
        R[k]["manifest"].setdefault("a06c", {"mask_true_share_of_dev_days": None})
        s = summarize(R[k])
        s.pop("mask_share", None)
        s["key"] = k
        s["share_invested_mean"] = _m(R[k]).get("exposure_capital_mean")
        s["max_open_risk_share"] = _m(R[k]).get("heat_max")
        return s
    S = {lab: summ(k) for lab, k in {"reference": "R-ref", "H-G1": "G-1x-H-G1", "H-G2": "G-1x-H-G2", "reference_2x": "R-ref-2x", "H-G1_2x": "G-2x-H-G1",
                                     "H-G2_2x": "G-2x-H-G2", "relaxed_cash_upper_bound": "D-relaxed"}.items()}
    # zero-cost portfolio figure: #9 ref/cost0.0x, stored output (not re-executed)
    z = idx9[idx9["label"] == "ref/cost0.0x"].iloc[0]
    zd = next((RUNS / SNAPSHOT_ID).glob(f"{int(z['run_no']):04d}-*"))
    zm = json.loads((zd / "metrics.json").read_text())["windows"]["dev"]["net"]
    S["zero_cost_9_ref_cost0.0x"] = {"trades": zm.get("n_trades"), "net_cagr": zm.get("cagr"), "max_dd": zm.get("max_drawdown"), "output_hash": z["output_hash"],
                                     "note": "#9 run, stored output, not re-executed; zero-cost portfolio figure"}
    res["strategies"] = S
    res["equal_weight_u0"] = bh
    pd.DataFrame(S).T.to_csv(out / "H_strategies.csv")
    yr, rg = [], []
    for lab, k in (("reference", "R-ref"), ("H-G1", "G-1x-H-G1"), ("H-G2", "G-1x-H-G2")):
        y = attribution.year_table(ctx, R[k]["trades"], R[k]["eq"])
        g = attribution.regime_table(ctx, R[k]["trades"])
        y.insert(0, "run", lab)
        g.insert(0, "run", lab)
        yr.append(y)
        rg.append(g)
    pd.concat(yr).to_csv(out / "H_strategy_by_year.csv", index=False)
    pd.concat(rg).to_csv(out / "H_strategy_by_regime.csv", index=False)
    rets = {lab: _daily_ret(R[k]["eq"], ctx.t0) for lab, k in (("reference", "R-ref"), ("H-G1", "G-1x-H-G1"), ("H-G2", "G-1x-H-G2"))}
    sr = {lab: float(v.mean() / v.std(ddof=1)) for lab, v in rets.items()}
    res["deflated_sharpe"] = {lab: stats.deflated_sharpe(rets[lab], np.array(list(sr.values())), N_TRIALS) for lab in rets}
    res["deflated_sharpe_note"] = "N_trials = 3 (reference + two arms); the 200 subset draws are controls, not trials; dispersion from these 3 runs only; #9 evaluated 755 configurations before."
    # ---- write tables and verdict CSVs
    for nm, df in {"D1_exposure_summary": t1, "D1_exposure_by_year": t1y, "D2_drawdown_vs_capital_deployed": t2, "D3_decomposition_of_the_gap": t3,
                   "D4_buy_and_hold_u0_totals": t4tot, "D4_buy_and_hold_u0_by_year": t4y, "D5_skips_and_cap_binding": t5, "D6_concentration": t6,
                   "D7_block_R_9_read_only": t7, "D8_random_subset_control_summary": t8}.items():
        df.to_csv(out / f"{nm}.csv", index=False)
    rows = []
    for h, d in H.items():
        v = d.get("verdict", {})
        rows.append({"hypothesis": h, "risk_per_leg_pct": d["risk_per_leg_pct"], "label": v.get("label"), "O1_arm": d.get("O1_arm"), "O1_ref": d.get("O1_ref"),
                     "O2_arm_net_cagr": d.get("O2_arm"), "O2_ref_net_cagr": d.get("O2_ref"), "O1_p_raw": d.get("O1_p"), "O1_p_BH": v.get("O1_BH"), "O1_p_BY": v.get("O1_BY"),
                     "O1_p_Bonferroni": v.get("O1_Bonferroni"), "O2_p_raw": d.get("O2_p"), "control_O1_p95": d.get("control_O1_p95"), "e_control": v.get("e_control"),
                     "windows_same_sign": (d.get("windows") or {}).get("same_sign"), "windows_evaluable": (d.get("windows") or {}).get("evaluable"),
                     "cost_2x_same_sign": (d.get("cost_2x") or {}).get("same_sign"), "below_buy_and_hold_of_u0": d.get("below_buy_and_hold_of_u0")})
    pd.DataFrame(rows).to_csv(out / "H_tests.csv", index=False)
    wr = []
    for h, d in H.items():
        for w in (d.get("windows") or {}).get("windows", []):
            wr.append({"hypothesis": h, **w})
    pd.DataFrame(wr).to_csv(out / "H_windows.csv", index=False)
    (out / "analysis.json").write_text(json.dumps(_jsonable(res), indent=1, default=str))
    print("analysis written:", out)
    return 0
