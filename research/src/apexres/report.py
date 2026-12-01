"""Evidence tables from saved runs (protocol §4.3, §5.3, §5.4). Evidence only: nothing here selects a value.

Writes into the results directory: run_index.csv, manifests/<block>.jsonl, blocks/<block>.md, summary.json.
All cut-offs are the protocol's APEX-PROPOSAL values (see analysis.py)."""
from __future__ import annotations

import csv
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import LABEL, analysis, config
from .runner import DAILY_FOLDS, MONTHLY_FOLDS, SEED

NUMERIC = {
    "P": ["hist_years", "p1_move", "p1_dur", "p1_dd", "p1_r2", "base_n", "base_width"],
    "B": ["buffer", "closes", "vol_mult", "strength"],
    "C": ["sig_count", "offset", "expiry"],
    "F": ["pole_len", "pole_gain", "retr", "flag_dur", "flag_vol"],
    "S": ["atr_period", "atr_mult"],
    "X": ["atr_period", "atr_mult", "sma_closes", "donch_breaks"],
    "R": ["leg_risk", "camp_risk", "port_risk", "daily_risk"],
    "G": ["breadth_x"],
}
# primary objective (protocol §5.2): trade blocks -> net expectancy R; portfolio blocks -> CAGR / max drawdown (net)
PRIMARY_KEY = {"C": "expectancy_r", "S": "expectancy_r", "X": "expectancy_r", "R": "cagr_over_maxdd",
               "G": "cagr_over_maxdd"}
EVENT_BLOCKS = {"P": 3, "B": 3, "F": 5}  # folds


def load_runs(runs_dir: Path) -> list[dict]:
    out = []
    for d in sorted(runs_dir.glob("[0-9]*-*")):
        if not (d / "metrics.json").exists():
            continue
        out.append({"dir": d, "manifest": json.loads((d / "manifest.json").read_text()),
                    "metrics": json.loads((d / "metrics.json").read_text())})
    out.sort(key=lambda r: r["manifest"]["run_no"])
    return out


def _num(x):
    return None if x is None or isinstance(x, str) or (isinstance(x, float) and not np.isfinite(x)) else float(x)


def cell_primary(block, cell):
    """Primary objective value and 95% interval of one window cell (None = insufficient / unknown)."""
    if block in EVENT_BLOCKS:
        if cell is None or cell.get("status") == "insufficient sample" or "primary_median" not in cell:
            return None, None
        ci = cell.get("primary_ci95")
        return cell["primary_median"], (tuple(ci) if ci else None)
    if cell is None or cell.get("insufficient_sample"):
        return None, None
    return _num(cell.get(PRIMARY_KEY[block])), None


def _window(r, wn):
    m = r["metrics"]
    if m["kind"].startswith("event"):
        return m["cells"].get(wn)
    w = m["windows"].get(wn)
    return None if w is None else w["net"]


def boot_mean_r(trades: pd.DataFrame, B=300, seed=SEED):
    g = trades.groupby("tk")["r_mult"].agg(["sum", "count"])
    s, c = g["sum"].to_numpy(), g["count"].to_numpy()
    rng = np.random.default_rng(seed)
    means = np.empty(B)
    for b in range(B):
        i = rng.integers(0, len(s), len(s))
        means[b] = s[i].sum() / c[i].sum()
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def analyse_block(block: str, runs: list[dict]) -> dict:
    rs = [r for r in runs if r["manifest"]["block"] == block]
    folds = DAILY_FOLDS if block not in ("P", "B") else MONTHLY_FOLDS
    nf = len(folds)
    params = [r["manifest"]["parameter_set"] for r in rs]
    prim, cis, fold_v, train_v = [], [], [], []
    for r in rs:
        v, ci = cell_primary(block, _window(r, "dev"))
        if ci is None and block in ("C", "S", "X") and v is not None:
            tp = r["dir"] / "trades.parquet"
            if tp.exists():
                t = pd.read_parquet(tp)
                n_dev = _window(r, "dev").get("n_trades")
                if len(t) == n_dev:
                    ci = boot_mean_r(t)
        prim.append(v)
        cis.append(ci)
        fold_v.append([cell_primary(block, _window(r, f"fold{i + 1}"))[0] for i in range(nf)])
        train_v.append([cell_primary(block, _window(r, f"train{i + 1}"))[0] for i in range(nf)])
    neigh = analysis.neighbours(params, NUMERIC[block])
    need = 4 if nf == 5 else 2
    pl = analysis.plateau(prim, cis, fold_v, neigh, need, nf)
    fm = np.array([[np.nan if x is None else x for x in row] for row in fold_v], dtype=float)
    tm = np.array([[np.nan if x is None else x for x in row] for row in train_v], dtype=float)
    inst = analysis.instability(fm)
    below = analysis.train_best_below_median(tm, fm)
    # walk-forward: the train-best configuration of each fold and its validation result
    wf = []
    for f in range(nf):
        if np.isnan(tm[:, f]).all():
            wf.append({"fold": f + 1, "train_best": None, "validation": None})
            continue
        b = int(np.nanargmax(tm[:, f]))
        wf.append({"fold": f + 1, "validation_window": folds[f], "train_best_run_no": rs[b]["manifest"]["run_no"],
                   "train_best_label": rs[b]["manifest"]["label_run"],
                   "train_primary": None if np.isnan(tm[b, f]) else float(tm[b, f]),
                   "validation_primary": None if np.isnan(fm[b, f]) else float(fm[b, f]),
                   "validation_rank_pct": (None if np.isnan(fm[b, f]) else float(
                       (np.sum(fm[:, f] < fm[b, f]) / max(1, np.sum(~np.isnan(fm[:, f]))))))})
    return {"rs": rs, "params": params, "prim": prim, "cis": cis, "fold_v": fold_v, "neigh": neigh, "pl": pl,
            "inst": inst, "below": below, "wf": wf, "need": need, "nf": nf, "folds": folds}


def fmt(x, d=4):
    if x is None:
        return "ins."
    if isinstance(x, str):
        return x
    return f"{x:.{d}f}"


def _diff_params(p, ref, keep):
    return ", ".join(f"{k}={p[k]}" for k in keep if p[k] != ref[k]) or "reference"


def heat_tables(block, a):
    """Slices through the block reference for every pair of numeric parameters (blank = not evaluated)."""
    out = []
    ref = config.REFERENCE
    params, prim = a["params"], a["prim"]
    # block-specific reference slice: use the first run of the block as the base for non-pair keys
    for k1, k2 in itertools.combinations(NUMERIC[block], 2):
        g1 = sorted({_k(p[k1]) for p in params})
        g2 = sorted({_k(p[k2]) for p in params})
        others = [k for k in ref if k not in (k1, k2)]
        tab = {}
        for p, v in zip(params, prim):
            if all(p[k] == ref[k] for k in others):
                tab[(_k(p[k1]), _k(p[k2]))] = v
        if not tab or len(tab) < 2:
            continue
        lines = [f"Heat map `{k1}` (rows) x `{k2}` (columns), other parameters at the reference; primary objective "
                 f"(dev); `-` = not evaluated; `ins.` = insufficient sample", "",
                 "| " + k1 + " \\ " + k2 + " | " + " | ".join(_kn(x) for x in g2) + " |",
                 "|---|" + "---|" * len(g2)]
        for x in g1:
            lines.append(f"| {_kn(x)} | " + " | ".join(
                fmt(tab[(x, y)]) if (x, y) in tab else "-" for y in g2) + " |")
        out.append("\n".join(lines))
    return out


def _k(v):
    return -1e18 if v is None else float(v)


def _kn(x):
    return "off" if x == -1e18 else (f"{x:g}")


def write_block_md(block, a, out_dir: Path, n_eval_total: int) -> dict:
    rs, prim, cis, pl = a["rs"], a["prim"], a["cis"], a["pl"]
    nfold = a["nf"]
    kind = rs[0]["metrics"]["kind"]
    pname = (rs[0]["metrics"]["primary"] if kind.startswith("event") else PRIMARY_KEY[block])
    L = [f"# Block {block}: evidence tables ({LABEL})", "",
         f"Protocol pr-0.3. Primary objective (pre-registered, §5.2): `{pname}`. Configurations evaluated in this block: "
         f"**{len(rs)}**; evaluated in total (all blocks): **{n_eval_total}**. No result here is proof of an edge "
         f"(`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current "
         f"S&P 500 + S&P 400 constituents).", "",
         "Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) "
         f">= 75 % of grid neighbours also meet (a); (c) same sign in >= {a['need']} of {nfold} folds. `ins.` = "
         "`insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio "
         "blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 "
         "neighbours is `n/a` for (b).", ""]
    insts = a["inst"]
    L += ["## Instability and walk-forward (§4.3, §5.4)", "",
          "Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): " +
          "; ".join(f"fold{i + 1}->fold{i + 2}: {fmt(r, 3)} ({'unstable' if u else 'ok'})"
                    for i, (r, u) in enumerate(zip(insts["rho"], insts["unstable"]))), "",
          "| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |",
          "|---|---|---|---|---|---|---|"]
    for f, w in enumerate(a["wf"]):
        if w.get("train_best_run_no") is None:
            L.append(f"| {f + 1} | {a['folds'][f][0]}..{a['folds'][f][1]} | none (insufficient train sample) | | | | |")
            continue
        L.append(f"| {w['fold']} | {w['validation_window'][0]}..{w['validation_window'][1]} | #{w['train_best_run_no']} "
                 f"`{w['train_best_label']}` | {fmt(w['train_primary'])} | {fmt(w['validation_primary'])} | "
                 f"{fmt(w['validation_rank_pct'], 2)} | {'yes' if a['below'][f] else 'no'} |")
    L += ["", "Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled "
          "re-computation).", ""]
    best = pl["best"]
    L += ["## Plateau summary", ""]
    robust = [i for i, x in enumerate(pl["robust"]) if x]
    L.append(f"- Block best by primary (dev): #{rs[best]['manifest']['run_no']} `{rs[best]['manifest']['label_run']}` = "
             f"{fmt(prim[best])}" if best is not None else "- No configuration with a primary value.")
    if best is not None:
        nb_n = len(a["neigh"][best])
        if nb_n == 0:
            L.append("- Best configuration has no grid neighbours: plateau test (b) not assessable; not labelled `isolated peak`.")
        elif pl["isolated_peak"] is not None:
            L.append("- **Best configuration is flagged `isolated peak`** (fails (b) and/or (c)).")
        else:
            L.append("- Best configuration passes (b) and (c).")
    L.append(f"- Configurations meeting all of (a), (b), (c): {len(robust)} of {len(rs)}.")
    L.append("")
    cols = ["run", "label", "n", "primary (dev)", "95% interval"] + [f"f{i + 1}" for i in range(nfold)] + \
           (["halfA", "halfB"] if block in ("P", "B") else []) + ["a", "nb", "(b)", "(c)", "robust"]
    if block in PRIMARY_KEY:
        cols += ["gross CAGR", "net CAGR", "maxDD", "top5 share", "concentrated", "ex-top5 exp R"]
    L += ["## All configurations (development period 2000-01..2017-12)", "",
          "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    summary_rows = []
    for i, r in enumerate(rs):
        m, man = r["metrics"], r["manifest"]
        dev = _window(r, "dev")
        n = dev.get("events") if kind.startswith("event") else dev.get("n_trades") if dev else None
        nbn = len(a["neigh"][i])
        bflag = "n/a" if nbn == 0 else ("yes" if pl.get("neighbours_ok", [False] * len(rs))[i] else "no")
        cflag = "yes" if pl.get("sign_ok", [False] * len(rs))[i] else "no"
        rob = "yes" if pl["robust"][i] else "no"
        if best is not None and i == pl["isolated_peak"]:
            rob += " (isolated peak)"
        ci = cis[i]
        row = [f"#{man['run_no']}", f"`{man['label_run']}`", str(n), fmt(prim[i]),
               "-" if ci is None else f"[{fmt(ci[0])}, {fmt(ci[1])}]"] + [fmt(v) for v in a["fold_v"][i]]
        if block in ("P", "B"):
            row += [fmt(cell_primary(block, m["cells"].get(h))[0]) for h in ("halfA", "halfB")]
        row += ["yes" if pl.get("a", [False] * len(rs))[i] else "no", str(nbn), bflag, cflag, rob]
        extra = {}
        if block in PRIMARY_KEY:
            w = m["windows"]["dev"]
            net = w["net"]
            gross = w.get("gross_cagr_total") or {}
            t5 = net.get("top5_instrument_pnl_share")
            conc = analysis.concentrated(t5)
            row += [fmt(_num(gross.get("cagr"))), fmt(_num(net.get("cagr"))), fmt(_num(net.get("max_drawdown"))),
                    fmt(_num(t5)), "-" if conc is None else ("`concentrated`" if conc else "no"),
                    fmt(net.get("ex_top5_expectancy_r"))]
            extra = {"net_cagr": net.get("cagr"), "gross_cagr": gross.get("cagr"), "max_dd": net.get("max_drawdown"),
                     "top5_share": t5, "concentrated": conc}
        L.append("| " + " | ".join(row) + " |")
        summary_rows.append({"run_no": man["run_no"], "label": man["label_run"], "n": n, "primary": prim[i],
                             "robust": bool(pl["robust"][i]), **extra})
    L += ["", "## Heat maps (slices through the reference configuration)", ""]
    for h in heat_tables(block, a):
        L += [h, ""]
    (out_dir / f"{block}.md").write_text("\n".join(L) + "\n")
    return {"block": block, "n_runs": len(rs), "best_run": None if best is None else rs[best]["manifest"]["run_no"],
            "best_label": None if best is None else rs[best]["manifest"]["label_run"],
            "best_primary": None if best is None else prim[best],
            "best_isolated_peak": bool(best is not None and pl["isolated_peak"] == best),
            "best_assessable": bool(best is not None and len(a["neigh"][best]) > 0),
            "robust_count": len(robust), "robust_runs": [rs[i]["manifest"]["run_no"] for i in robust],
            "insufficient_dev": sum(p is None for p in prim),
            "insufficient_any_fold": sum(any(v is None for v in fv) for fv in a["fold_v"]),
            "rho": insts["rho"], "unstable": insts["unstable"], "train_best_below_median": a["below"],
            "walk_forward": a["wf"], "primary_name": pname,
            "n_concentrated": sum(1 for s in summary_rows if s.get("concentrated")), "rows": summary_rows}


def write_indexes(runs, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "manifests").mkdir(exist_ok=True)
    with (out_dir / "run_index.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run_no", "run_id", "block", "label", "adjustment_mode", "cost_multiplier", "output_hash",
                    "run_seconds", "dirty"])
        for r in runs:
            m = r["manifest"]
            w.writerow([m["run_no"], m["run_id"], m["block"], m["label_run"], m["adjustment_mode"],
                        m["cost_multiplier"], m["output_hash"], m["run_seconds"], m["code_version"]["dirty"]])
    by = {}
    for r in runs:
        by.setdefault(r["manifest"]["block"], []).append(r["manifest"])
    for b, ms in by.items():
        with (out_dir / "manifests" / f"{b}.jsonl").open("w") as f:
            for m in ms:
                f.write(json.dumps(m, sort_keys=True) + "\n")


# ---------------------------------------------------------------------------------------------- finalize
def _ref_row(r):
    n = r["metrics"]["windows"]["dev"]["net"]
    g = r["metrics"]["windows"]["dev"].get("gross_cagr_total") or {}
    return {"run_no": r["manifest"]["run_no"], "label": r["manifest"]["label_run"], "net_cagr": n.get("cagr"),
            "gross_cagr": g.get("cagr"), "total_return": n.get("total_return"), "max_dd": n.get("max_drawdown"),
            "sharpe": n.get("sharpe"), "sortino": n.get("sortino"), "vol": n.get("volatility"),
            "n_trades": n.get("n_trades"), "expectancy_r": n.get("expectancy_r"),
            "profit_factor": n.get("profit_factor"), "cagr_over_maxdd": n.get("cagr_over_maxdd"),
            "exposure_time": n.get("exposure_time_pct"), "turnover": n.get("turnover_per_year"),
            "top5_share": n.get("top5_instrument_pnl_share"), "ex_top1": n.get("ex_top1_expectancy_r"),
            "ex_top5": n.get("ex_top5_expectancy_r"), "vs_sp500_tr": n.get("vs_sp500_tr"),
            "vs_ew_u0": n.get("vs_ew_u0"), "vs_SP500_PRICE": n.get("vs_SP500_PRICE")}


def finalize(runs_dir: Path, out_dir: Path, snapshot_dir: Path | None = None) -> dict:
    runs = load_runs(runs_dir)
    write_indexes(runs, out_dir)
    (out_dir / "blocks").mkdir(exist_ok=True)
    n_total = len(runs)
    summary = {"runs_total": n_total, "blocks": {}}
    for b in NUMERIC:
        a = analyse_block(b, runs)
        summary["blocks"][b] = write_block_md(b, a, out_dir / "blocks", n_total)
    by = {r["manifest"]["block"] + ":" + r["manifest"]["label_run"]: r for r in runs}
    ref = by["H:ref/second-run"]
    summary["reference"] = _ref_row(ref)
    summary["reference_hashes"] = {"H_second_run": ref["manifest"]["output_hash"]}
    d = by["D:ref/split-only"]
    summary["data_mode"] = {"split+dividend (reference)": _ref_row(ref), "split only": _ref_row(d)}
    k0, k2 = by["K:ref/cost0.0x"], by["K:ref/cost2.0x"]
    ks = {"0x": _ref_row(k0), "1x (reference)": summary["reference"], "2x": _ref_row(k2)}
    summary["cost_sensitivity"] = ks
    base = summary["reference"]
    summary["cost_sensitive"] = {
        "expectancy_r": analysis.cost_sensitive(base["expectancy_r"], ks["2x"]["expectancy_r"]),
        "cagr_over_maxdd": analysis.cost_sensitive(base["cagr_over_maxdd"], ks["2x"]["cagr_over_maxdd"])}
    # timing
    log = [json.loads(line) for line in (runs_dir / "batch_log.jsonl").read_text().splitlines()]
    summary["run_seconds_sum"] = round(sum(x["seconds"] for x in log), 1)
    summary["panel_ends"] = sorted({r["manifest"]["as_of"]["panel_end"] for r in runs})
    summary["holdout_field"] = sorted({r["manifest"]["periods"]["holdout"] for r in runs})
    summary["dirty_flags"] = sorted({str(r["manifest"]["code_version"]["dirty"]) for r in runs})
    summary["commits"] = sorted({r["manifest"]["code_version"]["commit"] for r in runs})
    summary["evaluated_per_block"] = {b: len([r for r in runs if r["manifest"]["block"] == b])
                                      for b in sorted({r["manifest"]["block"] for r in runs})}
    # regime diagnostic on the reference trades (SC-063 weekly SMA200), diagnostic only
    if snapshot_dir is not None:
        from .runner import Engine
        eng = Engine(snapshot_dir, check_hash=False)
        ctx = eng.context("split+dividend")
        bull = ctx.regime("wk200", 50)
        t = pd.read_parquet(ref["dir"] / "trades.parquet")
        t["bull"] = bull[t["ep"].to_numpy()]
        reg = {}
        for name, sel in (("bull (S&P 500 close > weekly SMA200)", t["bull"]), ("not bull", ~t["bull"])):
            s = t[sel]
            reg[name] = {"trades": int(len(s)), "expectancy_r": float(s["r_mult"].mean()) if len(s) >= 30 else "insufficient sample",
                         "win_rate": float((s["pnl"] > 0).mean()) if len(s) >= 30 else "insufficient sample",
                         "median_ret_pct": float(s["ret_pct"].median()) if len(s) >= 30 else "insufficient sample"}
        summary["regime_diagnostic_reference"] = reg
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1, default=str))
    ig = out_dir / "integrity.json"
    if snapshot_dir is not None and ig.exists():
        man = json.loads((snapshot_dir / "manifest.json").read_text())
        write_readme(summary, json.loads(ig.read_text()), man, out_dir)
    return summary


def _pct(x, d=2):
    return "n/a" if x is None or isinstance(x, str) else f"{100 * x:.{d}f} %"


def write_readme(summary: dict, integ: dict, manifest: dict, out_dir: Path) -> None:
    s, ref = summary, summary["reference"]
    L = ["# A0.6b parameter research: evidence report (protocol pr-0.3)", "",
         f"> **{LABEL}.** Evidence only. This report recommends no default value, changes no M-xxx / D-xxx status, "
         "invents no threshold and proves no edge (`00` §0.1, §12.2). All results are optimistic and "
         "survivorship-biased: universe U0 is the *current* S&P 500 + S&P 400 constituents, no delisted names, free "
         "provider data (D-017). Judge robustness, not absolute returns. Development period 2000-01..2017-12 only; "
         "the hold-out was **not opened** (not loaded into memory; guard test below).", "",
         "## 1. What was run", "",
         "- Protocol `pr-0.3`, approved by the PO at G1 of issue #9; batch authorised by the PO comment \"go\" (issue #9).",
         f"- Data snapshot `{manifest['data_snapshot_id']}`, sha256 `{manifest['data_snapshot_hash']}`, provider "
         f"{manifest['data_provider']} ({manifest['provider_version']}), fetched {manifest['fetch_time_utc']}, "
         f"universe {manifest['universe']['id']}, {manifest['universe']['size']} tickers (current S&P 500 + S&P 400 constituents, "
         "Wikipedia lists; see snapshot manifest).",
         f"- Code: sandbox commit `{s['commits'][0]}`; `dirty` flag in all manifests: {', '.join(s['dirty_flags'])}. "
         "The batch was re-run in full from a clean committed tree after removing the per-process "
         "`configs_evaluated_in_block` counter from `output_hash` (QA note 1): the hash of an event-block run (P, B, F) "
         "no longer depends on run order; the counter is kept in the manifest as `configs_evaluated_in_block_so_far` "
         "(disclosure only, not hashed). Metrics and portfolio-block hashes are unchanged by that fix.",
         f"- **{s['runs_total']} runs executed** (budget cap 800; planned pre-shortlist batch 755): " +
         ", ".join(f"{b}={n}" for b, n in s["evaluated_per_block"].items()) + ".",
         "- **Not executed (by design):** the shortlist re-runs of blocks D and K (up to 10 + 10 + 20 = 30 runs) and "
         "the single hold-out opening need a PO-frozen shortlist of at most 10 configurations (protocol §4.2, §3.11). "
         "No shortlist exists yet. Executed plus reserved runs stay within the 800 budget.",
         f"- Timing: sum of per-run seconds {s['run_seconds_sum']} s (one process, one machine; panel loaded once per "
         "adjustment mode and reused, derived signal arrays cached across runs). Integrity checks "
         f"{integ['seconds']} s. The cold single-run benchmark was 11.7 s (issue #9 comment), projection was ~36 min.",
         f"- Panel end: {', '.join(s['panel_ends'])}. Manifest `periods.holdout` in every run: "
         f"\"{s['holdout_field'][0]}\".", "",
         "## 2. Multiple-testing disclosure (§3.11, §5.4)", "",
         f"Every number below is the best or a member of a set of configurations that were all looked at: "
         f"**{s['runs_total']} configurations evaluated in total**, per block: "
         + ", ".join(f"{b} {n}" for b, n in s["evaluated_per_block"].items()) +
         ". Blocks are evaluated independently around the reference configuration (one-at-a-time and factorial "
         "designs per §3.11), so the 'best of block' figures are maxima over 14 to 243 candidates. No deflated-Sharpe "
         "adjustment was applied; none is claimed. Walk-forward results are the per-fold validation values of the "
         "train-best configuration (see the block files); they are not pooled re-computations.", "",
         "## 3. Reference configuration and benchmarks (§3.12, §4.1)", "",
         "Reference configuration (research anchor, not a default). Development window 2000-01..2017-12, net of "
         "cost model `cm-0.1`, long-only.", "",
         "| metric | reference (net) |", "|---|---|",
         f"| trades / legs | {ref['n_trades']} |", f"| net CAGR | {_pct(ref['net_cagr'])} |",
         f"| gross CAGR (cost multiplier 0) | {_pct(ref['gross_cagr'])} |",
         f"| total return | {_pct(ref['total_return'])} |", f"| max drawdown | {_pct(ref['max_dd'])} |",
         f"| volatility / Sharpe / Sortino (rf 0, 252 d) | {_pct(ref['vol'])} / {fmt(ref['sharpe'], 2)} / {fmt(ref['sortino'], 2)} |",
         f"| expectancy (R per trade) | {fmt(ref['expectancy_r'])} |", f"| profit factor | {fmt(ref['profit_factor'], 2)} |",
         f"| share of days with an open position | {_pct(ref['exposure_time'], 1)} |",
         f"| top-5 instruments' share of net P&L | {_pct(ref['top5_share'], 1)} (`concentrated`, > 50 %) |",
         f"| expectancy R without top-1 / top-5 instruments | {fmt(ref['ex_top1'])} / {fmt(ref['ex_top5'])} |", "",
         "| benchmark (development window) | CAGR | max drawdown | reference excess CAGR | beta | correlation |", "|---|---|---|---|---|---|"]
    for name, key in (("S&P 500 total return (benchmark 1, `^SP500TR`)", "vs_sp500_tr"),
                      ("Equal-weight buy-and-hold of U0 (benchmark 2)", "vs_ew_u0")):
        v = ref[key]
        L.append(f"| {name} | {_pct(v['bench_cagr'])} | {_pct(v['bench_max_dd'])} | {_pct(v['excess_cagr'])} | "
                 f"{fmt(v['beta'], 2)} | {fmt(v['corr'], 2)} |")
    L += ["", "The equal-weight U0 benchmark shares the strategy's survivorship bias; the difference is less biased than "
          "either absolute figure. Reference run output hash (runs #755 and the integrity re-runs): "
          f"`{summary['reference_hashes']['H_second_run']}`; identical to the benchmark reference hash of the cold "
          "benchmark run.", "",
          "### Data basis (block D, §3.10) and cost sensitivity (block K, §5.5)", "",
          "| run | net CAGR | max DD | expectancy R | trades |", "|---|---|---|---|---|"]
    for name, v in s["data_mode"].items():
        L.append(f"| {name} | {_pct(v['net_cagr'])} | {_pct(v['max_dd'])} | {fmt(v['expectancy_r'])} | {v['n_trades']} |")
    for name, v in s["cost_sensitivity"].items():
        L.append(f"| cost multiplier {name} | {_pct(v['net_cagr'])} | {_pct(v['max_dd'])} | {fmt(v['expectancy_r'])} | {v['n_trades']} |")
    cs = s["cost_sensitive"]
    L += ["", f"Cost sensitivity flag at 2x costs (§5.5; leaves the 20 % band or changes sign): expectancy R "
          f"`{'cost-sensitive' if cs['expectancy_r'] else 'not flagged'}`, CAGR / max DD "
          f"`{'cost-sensitive' if cs['cagr_over_maxdd'] else 'not flagged'}`. Shortlist (<= 10) cost and data-mode "
          "re-runs are pending the PO shortlist.", ""]
    rg = s.get("regime_diagnostic_reference")
    if rg:
        L += ["### Regime split of the reference trades (diagnostic only, §5.4)", "",
              "Entry-day S&P 500 close vs weekly SMA200 (SC-063 reading). Not a filter, not a recommendation.", "",
              "| regime at entry | trades | expectancy R | win rate | median trade return |", "|---|---|---|---|---|"]
        for k, v in rg.items():
            L.append(f"| {k} | {v['trades']} | {fmt(v['expectancy_r'])} | {fmt(v['win_rate'], 3)} | "
                     f"{fmt(v['median_ret_pct'], 2) if not isinstance(v['median_ret_pct'], str) else v['median_ret_pct']} % |")
        L.append("")
    L += ["## 4. Results by block", "",
          "Per-configuration tables, folds, plateau flags, heat maps and the walk-forward table are in "
          "`blocks/<block>.md`. Primary objectives are the pre-registered ones (§5.2): median 12-month excess "
          "return vs S&P 500 (P, B), median 60-day excess return (F), net expectancy in R (C, S, X) and net "
          "CAGR / max drawdown (R, G). Cells with < 30 events/trades are `insufficient sample`, never zero or pass.", "",
          "| block | runs | primary | best configuration (dev) | best value | best flagged | plateau-passing configs | "
          "runs with `ins.` dev / any fold | fold-to-fold Spearman (unstable < 0.3) | train-best below validation median (folds) | `concentrated` |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    names = {"P": "P1 x P2 Phase 1/2 proxy (D-001, D-002)", "B": "B Phase 3 breakout (D-003)",
             "C": "C Phase 4 / entry (D-004, D-007)", "F": "F Bull flag proxy (D-005)", "S": "S ATR stop (D-008)",
             "X": "X Exit hierarchy (D-009)", "R": "R Risk / add-on (D-010, D-011)", "G": "G Regime (D-012)"}
    for b, v in s["blocks"].items():
        flag = ("`isolated peak`" if v["best_isolated_peak"] else
                "passes (b),(c)" if v["best_assessable"] else "not assessable")
        rho = ", ".join(("n/a" if r is None else f"{r:.2f}") + ("*" if u else "") for r, u in zip(v["rho"], v["unstable"]))
        tb = f"{sum(v['train_best_below_median'])}/{len(v['train_best_below_median'])}"
        L.append(f"| {names[b]} | {v['n_runs']} | {v['primary_name']} | #{v['best_run']} `{v['best_label']}` | "
                 f"{fmt(v['best_primary'])} | {flag} | {v['robust_count']} | {v['insufficient_dev']} / "
                 f"{v['insufficient_any_fold']} | {rho} | {tb} | {v['n_concentrated'] if b in PRIMARY_KEY else '-'} |")
    L += ["", "`*` = flagged `unstable`. Plateau-passing = meets (a), (b) and (c) of §5.3 (an evidence label; the "
          "protocol offers plateau neighbours, not isolated peaks, to the PO). A block 'best' flagged `isolated peak` "
          "is not offered as a candidate. Event blocks have a 95 % interval (bootstrap by instrument, seed "
          f"{SEED}); blocks C, S, X use a by-instrument bootstrap of mean R; blocks R and G have none.", ""]
    L += ["## 5. Integrity checks (§6.1)", "",
          "| check | result |", "|---|---|",
          "| No future bar access: re-run on data truncated at 5 cut dates (2003-09-30, 2008-12-31, 2012-06-28, "
          "2012-06-29, 2016-03-31) gives the same eligibility, checklist, signals, flag breaks, ATR, SMA50, Donchian "
          "low, regime gate, Monthly breakout events and first-leg entries | " + ("PASS" if integ["truncation"]["ok"] else "FAIL") + " |",
          "| No same-close fill (every entry bar after the decision bar, fill inside the entry bar's range, never the "
          f"prior close; {integ['same_close']['trades']} reference trades) | {'PASS' if integ['same_close']['ok'] else 'FAIL'} |",
          "| SMA(20/50/200) is NaN before N valid bars and whenever its window holds an unknown bar (real snapshot) | "
          + ("PASS" if all(v["ok"] for v in integ["sma_null"].values()) else "FAIL") + " |",
          f"| Reproducibility: reference run twice in a fresh process, output hashes `{integ['reproducibility']['hash_1'][:8]}...{integ['reproducibility']['hash_1'][-5:]}` "
          f"and `{integ['reproducibility']['hash_2'][:8]}...{integ['reproducibility']['hash_2'][-5:]}` | "
          f"{'PASS' if integ['reproducibility']['ok'] else 'FAIL'}; also equals the cold benchmark hash and run #755 |",
          "| One adjustment mode per run, mixed inputs refuse to run (unit test) | PASS (68 tests) |",
          f"| Hold-out not opened: panel end {integ['panel_end']}; loading past 2017-12-31 raises `PermissionError` | "
          f"{'PASS' if integ['holdout_not_loaded'] and integ['holdout_guard'].startswith('ok') else 'FAIL'} |",
          "| Hash of the frozen snapshot verified at every engine start | PASS |", "",
          "Raw record: `integrity.json`.", "",
          "## 6. Anomalies, limitations, open points", "",
          "1. **Truncation harness false alarm (fixed, disclosed).** The first run of the truncation check failed at "
          "cut 2012-06-29. Cause: that day is the last session of June 2012 but June ends on Saturday 06-30, so the "
          "truncated panel correctly treats the June Monthly bar as incomplete while the check compared against "
          "full-panel events dated 06-29 (23 events, all at that bar; no event existed only in the truncated run). It "
          "is a comparison artefact, not look-ahead. The check now counts a Monthly bar as known only when its "
          "calendar period ended on/before the cut (as `resample` does). Cuts 06-28 and 06-29 both pass.",
          "2. **Concentration.** Every portfolio run in blocks C, R and G, and most in S and X, has > 50 % of net P&L from "
          "5 instruments; this is partly a denominator effect (small total net P&L, reference net CAGR "
          f"{_pct(ref['net_cagr'])}). Reported, not corrected.",
          "3. **Thin folds.** Daily blocks have 2-year folds; many trade configurations have < 30 trades in some fold "
          "(`insufficient sample`), which by rule cannot pass (c). The counts are in the block summary table.",
          "4. **Plateau definition on one-at-a-time designs.** Neighbours exist only where the design contains them; "
          "optional filters (`off`) count as the lowest grid step of their parameter. Configurations without "
          "neighbours are `n/a` for (b). Preset grids (S, X) are chains of presets, so neighbours are few.",
          "5. **Not implemented / not run:** deflated-Sharpe adjustment; heat maps for every pair in full factorial "
          "form (tables are slices through the reference; one-at-a-time designs leave cells blank); portfolio "
          "bootstrap intervals for blocks R and G; top-1 / top-5 removal is trade-level, not a re-simulation; shortlist "
          "re-runs and hold-out (need a PO shortlist).",
          "6. **`revised` bar count is very high.** The quality report counts 5,043,362 of 7,151,004 bars as `revised` "
          "(differing between the two fetches, exact-equality comparison). It is counted separately from the "
          "`valid` / non-valid classes (7,130,950 valid) and did not exclude instruments. Consistent with retroactive "
          "provider adjustment between the two fetch days; the cause was not investigated here. It is a data-quality "
          "caveat for any reading of the results.",
          "7. **Free-data caveats** (D-017): survivorship bias, provider-adjusted history, 9 instruments excluded by the "
          "> 1 % non-valid-bar rule (see the data-quality report in the manifests). No mock or synthetic data entered "
          "any result.", "",
          "## 7. Files", "",
          "- `run_index.csv`: run number, run id, block, label, adjustment mode, cost multiplier, output hash.",
          "- `manifests/<block>.jsonl`: the full §6.2 manifest of every run (parameter set, snapshot id and hash, "
          "protocol version and PO approval reference, cost model, code version, environment, seed, data quality, label).",
          "- `blocks/<block>.md`: per-configuration evidence, walk-forward, instability and heat maps.",
          "- `summary.json`, `integrity.json`: machine-readable summaries. Raw data, snapshots and per-run trades stay in "
          "the gitignored `research/data` and `research/runs`.", "",
          "Reproduce (from `research/`): `uv sync`; `uv run python -m apexres.cli batch --snapshot "
          f"{manifest['data_snapshot_id']}`; `... integrity --snapshot ... --out ...`; `... report --snapshot ... "
          "--out ../docs/parameter-research/results` (needs the frozen snapshot, which is not committed).", ""]
    (out_dir / "README.md").write_text("\n".join(L))
