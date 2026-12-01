"""Analysis of the finished 221 runs: Part A tables, Part B event study, strategy-level comparison, controls,
deflated Sharpe. Writes JSON + CSV into the results directory (docs/parameter-research/results/a0.6c/)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from .. import analysis as an
from ..runner import Engine, _jsonable
from . import HYPOTHESES, N_DRAWS, REFERENCE_HASH, SNAPSHOT_ID, attribution, partb, stats
from .runs import out_dir, run_keys


def load_run(d: Path) -> dict:
    return {"manifest": json.loads((d / "manifest.json").read_text()), "metrics": json.loads((d / "metrics.json").read_text()),
            "trades": pd.read_parquet(d / "trades.parquet"), "eq": np.load(d / "equity.npy").astype(float)}


def summarize(r: dict) -> dict:
    w = r["metrics"]["windows"]["dev"]
    n, g = w["net"], w["gross_cagr_total"]
    tr = r["trades"]
    return {"trades": int(len(tr)), "net_cagr": n.get("cagr"), "gross_cagr": g["cagr"] if g else None, "max_dd": n.get("max_drawdown"),
            "sharpe": n.get("sharpe"), "sortino": n.get("sortino"), "expectancy_r": n.get("expectancy_r"), "profit_factor": n.get("profit_factor"),
            "cagr_over_maxdd": n.get("cagr_over_maxdd"), "exposure_time": n.get("exposure_time_pct"),
            "top5_share": n.get("top5_instrument_pnl_share"), "concentrated": an.concentrated(n.get("top5_instrument_pnl_share")),
            "vs_sp500_tr_excess_cagr": (n.get("vs_sp500_tr") or {}).get("excess_cagr") if isinstance(n.get("vs_sp500_tr"), dict) else None,
            "vs_ew_u0_excess_cagr": (n.get("vs_ew_u0") or {}).get("excess_cagr") if isinstance(n.get("vs_ew_u0"), dict) else None,
            "insufficient_trade_sample": bool(n.get("trade_metrics") == "insufficient sample"),
            "output_hash": r["manifest"]["output_hash"], "mask_share": r["manifest"]["a06c"]["mask_true_share_of_dev_days"]}


def main(out: str) -> int:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rd = out_dir()
    keys = [k["key"] for k in run_keys()]
    missing = [k for k in keys if not (rd / k / "metrics.json").exists()]
    if missing:
        raise SystemExit(f"runs missing: {len(missing)} e.g. {missing[:3]}")
    eng = Engine(__import__("apexres.paths", fromlist=["SNAPSHOTS"]).SNAPSHOTS / SNAPSHOT_ID)
    ctx = eng.context("split+dividend")
    inp = partb.Inputs(ctx)
    ref = load_run(rd / "A-ref")
    res: dict = {"label": "RESEARCH — optimistic, survivorship-biased; not product data"}
    # ---- hashes
    hashes = {k: json.loads((rd / k / "manifest.json").read_text())["output_hash"] for k in keys}
    res["hash_checks"] = {"reference_expected": REFERENCE_HASH, "A-ref": hashes["A-ref"], "A-ref_matches": hashes["A-ref"] == REFERENCE_HASH,
                          "A-repeat_equal": hashes["A-repeat"] == hashes["A-ref"],
                          "filtered_repeat_equal": {h: hashes[f"B-rep-{h}"] == hashes[f"B-filt-{h}"] for h in HYPOTHESES}}
    # ---- Part A
    cfg = ref["manifest"]["parameter_set"]
    A = {}
    A["funnel"] = attribution.funnel(ctx, cfg, ref["metrics"])
    A["exits"] = attribution.exit_table(ref["trades"])
    A["years"] = attribution.year_table(ctx, ref["trades"], ref["eq"])
    A["regime"] = attribution.regime_table(ctx, ref["trades"])
    A["mfe"] = attribution.mfe_table(ref["trades"])
    conc = attribution.concentration(ref["trades"], ctx.p.tickers)
    cost = attribution.cost_split(ref["trades"])
    gross_run = load_run(rd / "A-gross")
    A["tie"] = attribution.tie_out(ref["metrics"], conc, cost, len(ref["trades"]))
    w = ref["metrics"]["windows"]["dev"]
    res["A"] = {"concentration": conc, "cost_split": cost,
                "exposure": {k: w["net"].get(k) for k in ("exposure_time_pct", "exposure_capital_mean", "concurrent_mean", "concurrent_max", "heat_mean", "heat_max")},
                "net": {k: w["net"].get(k) for k in ("cagr", "total_return", "max_drawdown", "sharpe", "expectancy_r", "profit_factor", "n_trades")},
                "gross_same_trades_cagr": w["gross_cagr_total"]["cagr"], "gross_same_trades_total_return": w["gross_cagr_total"]["total_return"],
                "gross_zero_cost_run": {"cagr": gross_run["metrics"]["windows"]["dev"]["net"]["cagr"], "trades": int(len(gross_run["trades"])),
                                        "max_dd": gross_run["metrics"]["windows"]["dev"]["net"]["max_drawdown"], "hash": hashes["A-gross"]},
                "signals": ref["metrics"]["signals"]}
    for k, df in A.items():
        df.to_csv(out / f"A_{k}.csv", index=False)
    wm = attribution.worst_months(ctx, inp, ref["eq"])
    for nm in ("worst_10pct", "worst_20pct"):
        wm[nm]["table"].to_csv(out / f"A_{nm}_months.csv", index=False)
    wm["all_months"].to_csv(out / "A_months_all.csv", index=False)
    res["worst_months"] = {nm: {"months": wm[nm]["months"], "flag": wm[nm]["flag"]} for nm in ("worst_10pct", "worst_20pct")}
    # ---- availability
    av = inp.availability()
    av.to_csv(out / "B_availability_per_decision_date.csv", index=False)
    res["availability_summary"] = {"decision_months": int(len(av)), "months_with_zero_scored": int((av["scored"] == 0).sum()),
                                   "min_scored_nonzero": int(av.loc[av["scored"] > 0, "scored"].min()), "max_scored": int(av["scored"].max())}
    # ---- Part B event study
    ev = partb.run_event_study(inp)
    res["B_events"] = ev
    # ---- strategy level
    srows = {"A-ref": summarize(ref)}
    runs = {"A-ref": ref}
    for h in HYPOTHESES:
        r = load_run(rd / f"B-filt-{h}")
        runs[h] = r
        s = summarize(r)
        c2 = load_run(rd / f"B-cost-{h}")
        s["net_cagr_2x_cost"] = c2["metrics"]["windows"]["dev"]["net"].get("cagr")
        s["expectancy_r_2x_cost"] = c2["metrics"]["windows"]["dev"]["net"].get("expectancy_r")
        s["cost_sensitive_cagr"] = bool(an.cost_sensitive(s["net_cagr"], s["net_cagr_2x_cost"]))
        s["cost_sensitive_expectancy"] = bool(an.cost_sensitive(s["expectancy_r"], s["expectancy_r_2x_cost"]))
        srows[h] = s
    srows["A-ref"]["net_cagr_2x_cost"] = None  # 2x for the reference is block K of #9 (0.64 %), not rerun here
    res["strategies"] = srows
    # random controls
    rnd = {}
    for kind in ("T", "H6"):
        vals = {"net_cagr": [], "expectancy_r": [], "cagr_over_maxdd": [], "trades": [], "max_dd": []}
        for d in range(N_DRAWS):
            m = json.loads((rd / f"B-rand-{kind}-{d:03d}" / "metrics.json").read_text())["windows"]["dev"]["net"]
            vals["net_cagr"].append(m.get("cagr")); vals["expectancy_r"].append(m.get("expectancy_r"))
            vals["cagr_over_maxdd"].append(m.get("cagr_over_maxdd")); vals["trades"].append(m.get("n_trades")); vals["max_dd"].append(m.get("max_drawdown"))
        rnd[kind] = {}
        for k, v in vals.items():
            a = np.array([x if x is not None else np.nan for x in v], float)
            f = a[np.isfinite(a)]
            rnd[kind][k] = {"n": int(len(f)), "mean": float(f.mean()), "p5": float(np.percentile(f, 5)), "p50": float(np.percentile(f, 50)),
                            "p95": float(np.percentile(f, 95)), "min": float(f.min()), "max": float(f.max()), "values": a.tolist()}
    res["random_strategy_controls"] = {kind: {k: {kk: vv for kk, vv in d.items() if kk != "values"} for k, d in v.items()} for kind, v in rnd.items()}
    pct = {}
    for h in HYPOTHESES:
        kind = "H6" if h == "H6" else "T"
        s = srows[h]
        pct[h] = {}
        for k, key in (("net_cagr", "net_cagr"), ("expectancy_r", "expectancy_r"), ("cagr_over_maxdd", "cagr_over_maxdd")):
            v = np.array(rnd[kind][k]["values"], float)
            v = v[np.isfinite(v)]
            x = s.get(key)
            pct[h][k] = None if x is None or len(v) == 0 else {"value": x, "share_of_random_runs_below": float((v < x).mean()), "above_p95": bool(x > np.percentile(v, 95))}
    res["strategy_vs_random_percentile"] = pct
    # deflated Sharpe, N_trials = 7 (six filtered + reference), per-day sharpe
    def daily_ret(r):
        e = r["eq"]
        t0 = ctx.t0
        w = e[t0 - 1:] if np.isfinite(e[t0 - 1]) else np.r_[1_000_000.0, e[t0:]]
        return w[1:] / w[:-1] - 1.0
    rets = {k: daily_ret(r) for k, r in runs.items()}
    sr = {k: float(v.mean() / v.std(ddof=1)) for k, v in rets.items()}
    res["deflated_sharpe"] = {k: stats.deflated_sharpe(rets[k], np.array(list(sr.values())), len(sr)) for k in rets}
    res["deflated_sharpe_note"] = "N_trials = 7 (six filtered strategies + unfiltered reference); cross-trial Sharpe dispersion estimated from these seven runs only."
    # by year and regime of each filtered strategy
    yr, rg = {}, {}
    for k, r in runs.items():
        yr[k] = attribution.year_table(ctx, r["trades"], r["eq"])
        rg[k] = attribution.regime_table(ctx, r["trades"])
        yr[k].insert(0, "run", k); rg[k].insert(0, "run", k)
    pd.concat(yr.values()).to_csv(out / "B_strategy_by_year.csv", index=False)
    pd.concat(rg.values()).to_csv(out / "B_strategy_by_regime.csv", index=False)
    # event tables
    rows = []
    for h, e in ev["hypotheses"].items():
        for key in ("O1", "O2"):
            i = ev["adjusted"]["keys"].index(f"{h}-{key}") if f"{h}-{key}" in ev["adjusted"]["keys"] else None
            rows.append({"hypothesis": h, "outcome": key, "estimate": e.get(key), "ci95_low": e.get(key + "_ci95", [None, None])[0],
                         "ci95_high": e.get(key + "_ci95", [None, None])[1], "p_raw": e.get(key + "_p"),
                         "p_BH": ev["adjusted"]["BH"][i] if i is not None else None, "p_BY": ev["adjusted"]["BY"][i] if i is not None else None,
                         "p_Bonferroni": ev["adjusted"]["Bonferroni"][i] if i is not None else None})
    pd.DataFrame(rows).to_csv(out / "B_tests.csv", index=False)
    frows = []
    for h, e in ev["hypotheses"].items():
        for f in e["folds"]:
            frows.append({"hypothesis": h, **{k: v for k, v in f.items()}})
    pd.DataFrame(frows).to_csv(out / "B_folds.csv", index=False)
    yrows = []
    for h, e in ev["hypotheses"].items():
        for y, d in e["by_year"].items():
            yrows.append({"hypothesis": h, "decision_year": y, **d})
    pd.DataFrame(yrows).to_csv(out / "B_by_decision_year.csv", index=False)
    srows2 = []
    for h, e in ev["hypotheses"].items():
        for fr, d in e.get("sensitivity_fractions", {}).items():
            srows2.append({"hypothesis": h, "fraction": fr, **d})
    pd.DataFrame(srows2).to_csv(out / "B_sensitivity_fractions.csv", index=False)
    pd.DataFrame(srows).T.to_csv(out / "B_strategies.csv")
    (out / "analysis.json").write_text(json.dumps(_jsonable(res), indent=1, default=str))
    print("analysis written:", out)
    return 0
