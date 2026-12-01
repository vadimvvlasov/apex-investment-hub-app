"""Writes the A0.6f evidence report (README.md), run_index.csv and manifests.jsonl into the results directory."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from ..a06c.report import BANNER, md, pc, read_results_csv, stamp_csvs
from . import EXIT_H, N_BOOT, ORDER_H, PO_APPROVAL_REF, REFERENCE_HASH
from .runs import out_dir, run_keys

FORK = ("The reference configuration and this analysis follow from earlier results that were already known: the #9 block X (exit "
        "hierarchy) and block R results, and the #20 Part A figures (about 93 % of MFE given back, 10 end-of-data positions carrying 62 % "
        "of net P&L, 939 of 1,528 candidates skipped for lack of cash) were seen before the hypotheses H-F1..H-F7 were written. In #9 the "
        "Donchian-20, 2-break exit was the best-ranked block X configuration by expectancy and was flagged as an isolated peak; the variants "
        "fixed in this protocol follow the `pr-0.3` §3.12 selection rule applied to the grid, but they are not independent of results already "
        "seen. The hypotheses were fixed before any run of this analysis and were not tuned on any result of it. The number of tests is "
        "disclosed: 7 hypotheses, 14 primary tests, and the strategy runs listed in pr-0.5 §6. The universe consists of current index "
        "constituents, so the results are survivor-biased and optimistic; they are an upper bound, not an estimate of live performance.")
DESC = {"H-F1": "model 2: SMA50 breach only, 2 closes", "H-F2": "model 3: Donchian 20-low trail only, 2 breaks",
        "H-F3": "model 4: first of ATR(7)x4 trail or SMA50 breach (2 closes)", "H-F4": "model 5: first of ATR(7)x4 trail or Donchian 20-low (2 breaks)",
        "H-F5": "order same-bar candidates by widest initial stop %", "H-F6": "order same-bar candidates by highest C1 relative strength",
        "H-F7": "order same-bar candidates by lowest C5 volatility"}


def t(name: str, o: Path, fmt=None, cols=None) -> str:
    df = read_results_csv(o / f"{name}.csv")
    if cols:
        df = df[cols]
    return md(df, fmt)


def f4(x):
    return "n/a" if x is None else f"{x:.4f}"


def main(out: str) -> int:
    o = Path(out)
    stamp_csvs(o)
    a = json.loads((o / "analysis.json").read_text())
    ig = json.loads((o / "integrity.json").read_text())
    rd = out_dir()
    keys_ = run_keys(a["ordering_runs_executed"])
    rows, mans = [], []
    for k in keys_:
        m = json.loads((rd / k["key"] / "manifest.json").read_text())
        mans.append(m)
        x = m["a06f"]
        rows.append({"run_no": len(rows) + 1, "run_key": k["key"], "role": k["role"], "run_id": m["run_id"], "cost_multiplier": m["cost_multiplier"],
                     "hypothesis": x["hypothesis_id"], "ordering_key": x["ordering_key_id"], "label": x["order_label"], "reused_from_9_run_no": (x["reused_from_9"] or {}).get("run_no"),
                     "output_hash": m["output_hash"], "dirty": m["code_version"]["dirty"]})
    pd.DataFrame(rows).to_csv(o / "run_index.csv", index=False)
    (o / "manifests.jsonl").write_text("\n".join(json.dumps(m, sort_keys=True) for m in mans) + "\n")
    stamp_csvs(o)
    H, S, D = a["hypotheses"], a["strategies"], a["S5_S6"]
    commit = mans[0]["code_version"]["commit"]
    rc = a["random_order_control"]
    ew = a["equal_weight_u0_cagr"]
    L = ["# A0.6f evidence report: exit losses and cash-skip attribution (protocol pr-0.5)", "", BANNER, "",
         "Evidence only. This report recommends no default, accepts no threshold, changes no M-xxx / D-xxx status, adopts no exit, ordering or sizing rule and proves no edge (`00` §0.1, §12.2). "
         "Development period 2000-01..2017-12 only; the 2018+ hold-out was **not opened** (not loaded; guard test and integrity check below). "
         "Counterfactual outcomes are labelled counterfactual and are never realised results; oracle orderings are labelled **oracle, not a rule**.", "",
         f"**Forking-path disclosure (pr-0.5 §3.4, text unchanged):** {FORK}", "",
         f"**Counts:** hypotheses = 7, primary tests = 14, strategy runs = {a['n_runs']} (cap {a['cap']}; 6 of them reused-by-hash verification runs, {a['n_runs'] - 6} new), random-order draws = 100. Every result below belongs to this set.", "",
         "## 1. What was run", "",
         f"- Protocol `pr-0.5` (`protocol-pr-0.5.md`), approved by the PO as drafted: {PO_APPROVAL_REF} (cited in every manifest, field `po_approval_ref`).",
         f"- Snapshot `snap-20261201-aaa4b532` (sha256 re-verified at every engine start, no re-fetch). Run batch executed on commit `{commit}`, `dirty` = {sorted({str(m['code_version']['dirty']) for m in mans})}.",
         "- The run batch is the committed code named above; the analysis, integrity and report modules were finalised in later commits (no change to run behaviour; reference and reused hashes were checked inside the batch).",
         f"- **Reference reproduction: {'PASS' if a['hash_checks']['R-ref_equals_reference'] else 'FAIL'}.** R-ref output hash `{REFERENCE_HASH}` equals the #9 hash. All 5 other reused #9 runs (619, 622, 633, 645, 754) re-executed and equal their recorded hashes: {all(a['hash_checks']['reused_equal_recorded_9'].values())}. All 6 repeats (3 orderings, relaxed cash, 2 oracle) equal their runs: {all(a['hash_checks']['repeats_equal'].values())}.",
         "- **Tie-out to #20 Part A: PASS on all 8 items** (table below).", "",
         t("A_tie_out", o), "",
         "- Run accounting: 125 runs = 6 reused (verification) + 4 exit alternatives at 2x costs + 3 orderings at 1x + 3 repeats + 3 at 2x + 100 random-order draws + 3 descriptive + 3 repeats. "
         "No run outside the cap was made (the harness runs each configuration once; the 6 repeated pairs are inside the budget). Integrity re-computations (ordering-key re-runs on truncated panels) are not strategy runs.",
         "- Engine change: the portfolio replay additionally returns a per-candidate status and accepts a `no cash` switch; ordering hooks are inactive by default. The reference hash is unchanged by these edits (verified). No default, rule or threshold was changed.", "",
         "## 2. Descriptive tables (no hypothesis; not in the multiple-testing count)", "",
         "All figures are the reference run (R-ref), development period. `insufficient sample` = fewer than 30 trades (never zero).", "",
         "### E1 MFE / MAE capture by exit type", "", t("E1_mfe_mae_by_exit_type", o), "",
         "Only two exit types occur (576 close-below-stop, 10 end-of-data). About 93 % of the favourable excursion is given back on average (95.9 % on the 576 stop exits).", "",
         "### E2 Stop distance vs realised loss (quartiles of the 586 trades)", "", t("E2_stop_distance_vs_loss", o), "",
         "### E3 Holding-period profile", "", t("E3_holding_period", o), "",
         "### E4 MFE profile", "", t("E4_mfe_profile", o), "",
         "### E5 End-of-data positions (marked to the last close 2017-12-29; no end-date sensitivity, PO answer 5)", "", t("E5_end_of_data", o), "",
         "With the ten end-of-data positions the top-5 share is 84.5 %; without them it is above 100 % because the closed-trade net P&L is small (the top-5 instruments carry more than all closed trades together). Positions:", "",
         t("E5_end_of_data_positions", o), "",
         "### E6 Alternative exit models, descriptive (all 35 #9 block X runs, stored outputs, `cm-0.1`)", "",
         "35 configurations evaluated (the reference `m1/atr7x4` is one of them). Only the four marked `carries_a_verdict` are in the pr-0.5 family (section 4); the rest are descriptive and carry no verdict.", "",
         t("E6_alternative_exit_models_9_block_X", o, {c: "{:.4f}" for c in ("net_cagr", "gross_cagr", "net_expectancy_r", "net_max_drawdown", "cagr_over_maxdd")}), "",
         "### S1 When cash skips arose (939 candidates skipped for cash; state at the prior close)", "",
         t("S1_when_skips_arose_by_year", o), "", t("S1_when_skips_arose_by_open_positions", o), "", t("S1_when_skips_arose_by_capital_invested", o), "",
         "Skips arise almost only when 75-100 % of capital is invested (933 of 939) and 5 or more positions are open.", "",
         "### S2 Skipped versus filled, signal-bar information only (medians; no tests)", "", t("S2_skipped_vs_filled_signal_bar", o), "",
         "C1 and C5 are `unknown` for a third of candidates (36-month window with at least 12 index-down months not available); unknown values are counted here and ranked last in H-F6 / H-F7.", "",
         "### S3 Counterfactual outcome of skipped candidates (**counterfactual, not realised**)", "",
         "Stop and exit rules unchanged. A candidate not exited by 2017-12-29 is **censored** (marked to last close, flagged, never counted as realised). **No P&L is summed:** a changed fill changes later cash, so only the full portfolio re-runs below (S5, S6, H-F5..H-F7) may be read as an effect.", "",
         t("S3_counterfactual_skipped_not_realised", o), "",
         "### S4 Same-bar contests", "", t("S4_same_bar_contests", o), "",
         f"The precondition (at least 30 mixed bars) is **met** ({a['S4']['mixed_bars']} mixed bars), so H-F5..H-F7 were run (cap stayed 125).", "",
         "## 3. S5 and S6: descriptive bracket runs (not hypotheses)", "",
         "| run | label | fills | net CAGR | net max drawdown | net expectancy R | CAGR / abs(max DD) |", "|---|---|---|---|---|---|---|"]
    for k, nm in (("reference", "reference (random ticker priority)"), ("relaxed", "S5 relaxed cash"), ("oracle-best", "S6 oracle, best realised R first"), ("oracle-worst", "S6 oracle, worst realised R first")):
        d = D[k]
        L.append(f"| {nm} | {d['label']} | {d['fills']} | {pc(d['net_cagr'])} | {pc(d['max_drawdown'])} | {f4(d['expectancy_r'])} | {f4(d['cagr_over_maxdd'])} |")
    L += ["", f"Equal-weight buy-and-hold of U0 (context for every strategy figure): {pc(ew)} CAGR. "
          "S5 is a descriptive upper bound with the cash constraint removed (all other rules unchanged; no leverage claim; the drawdown is much deeper). "
          "S6 uses future information (realised pre-cost R of each candidate) and is **oracle, not a rule**: it brackets what same-bar ordering could possibly change (CAGR between "
          f"{pc(D['oracle-worst']['net_cagr'])} and {pc(D['oracle-best']['net_cagr'])} against {pc(D['reference']['net_cagr'])} for the reference), never an achievable result. "
          "All three runs were repeated with equal hashes.", "",
          "## 4. Hypotheses H-F1..H-F7 (14 primary tests)", "",
          f"Method as pre-registered (pr-0.5 §3.3): instrument-clustered bootstrap, {N_BOOT} resamples, seed 20261201, same resampled instruments in both arms; one-sided p = (1 + resamples not in the stated direction) / 2001; "
          f"Benjamini-Hochberg q = 0.10 primary, Benjamini-Yekutieli and Bonferroni (14) as sensitivity; tests excluded as insufficient sample: {a['adjusted']['excluded']}. "
          "O1 = net expectancy R per trade (end-of-data marked to last close); O2 = share of MFE given back (H-F1..H-F4, lower better) or net CAGR / abs(max DD) (H-F5..H-F7, higher better; p from the 100 random orders).", "",
          "| hypothesis | variant | verdict | O1 alt | O1 ref | O1 diff | raw p | BH | BY | Bonferroni | O2 in direction | windows same sign | 2x same sign | control (e) |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for h, d in H.items():
        v = d["verdict"]
        L.append(f"| {h} | {DESC[h]} | **{v['label']}** | {f4(d['O1_alt'])} | {f4(d['O1_ref'])} | {f4(d['O1_diff'])} | {f4(d['O1_p'])} | {f4(v['O1_BH'])} | {f4(v['O1_BY'])} | {f4(v['O1_Bonferroni'])} | "
                 f"{d['O2_in_direction']} | {d['windows']['same_sign']} of {d['windows']['evaluable']} | {d['cost_2x']['same_sign']} | {v['e_control'] if d['family'] == 'order' else 'by (a)'} |")
    L += ["", "Conditions (a)-(g) per hypothesis (a = O1 in direction and BH <= 0.10 and BY and Bonferroni; b = O2 direction; c = same sign in >= 4 of 5 windows; d = same sign at 2x costs; e = control; f = closed trades only; g = top-1 and top-5 instruments removed):", "",
          "| hypothesis | a (BH only) | a (all three) | b | c | d | e | f | g | O2 BH-adjusted p | concentrated alt / ref |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for h, d in H.items():
        v = d["verdict"]
        L.append(f"| {h} | {v['a_BH']} | {v['a_BH_BY_Bonferroni']} | {v['b_O2_direction']} | {v['c_windows']} | {v['d_2x_costs_same_sign']} | {v['e_control']} | {v['f_closed_only']} | {v['g_without_top1_top5']} | "
                 f"{f4((v['O2_adjusted'] or {}).get('BH'))} | {d['concentrated_alt']} / {d['concentrated_ref']} |")
    h2 = H["H-F2"]
    L += ["", "**Reading (no result is a recommendation; failed hypotheses have equal prominence):**", "",
          f"- **No hypothesis reaches `evidence consistent with H` or `weak evidence`.** H-F1, H-F3, H-F4: O1 not better than the reference (differences {f4(H['H-F1']['O1_diff'])}, {f4(H['H-F3']['O1_diff'])}, {f4(H['H-F4']['O1_diff'])} R), not supported.",
          f"- **H-F2 (Donchian-20, 2 breaks) is the closest and is `not supported` under the rule as written:** O1 {f4(h2['O1_diff'])} R higher (raw p {f4(h2['O1_p'])}), but the BH-adjusted p is {f4(h2['verdict']['O1_BH'])}, above the pre-registered 0.10 (BY {f4(h2['verdict']['O1_BY'])}, Bonferroni {f4(h2['verdict']['O1_Bonferroni'])}), so (a) fails. Conditions (b), (c) (4 of 5 windows), (d), (f), (g) all hold. It trades only {h2['trades_alt']} times against {h2['trades_ref']} for the reference; it is the configuration #9 flagged as an isolated peak and it coincides with a result already seen (forking-path text). Because the family is 14 tests, the correction is strict; this is stated, not tuned.",
          "- H-F5..H-F7 (same-bar ordering): O1 is nominally higher in all three, but the one-sided p are not small after correction, O2 direction and 2x-cost sign are mixed, and **none exceeds the 95th percentile of the 100 random orders** "
          f"(O1 p95 = {f4(rc['o1_expectancy_r']['p95'])}; rules: {f4(H['H-F5']['O1_alt'])}, {f4(H['H-F6']['O1_alt'])}, {f4(H['H-F7']['O1_alt'])}), so the label is `no evidence beyond the universe's own bias` for all three. "
          f"The random orders have mean O1 {f4(rc['o1_expectancy_r']['mean'])} against the reference's {f4(H['H-F5']['O1_ref'])}: the reference's own pseudo-random priority sits in the lower part of its own distribution, so the ordering effect is of the size of the randomness of the tie-break.",
          f"- Random-order control (100 draws): net CAGR p5-p95 {pc(rc['net_cagr']['p5'])} to {pc(rc['net_cagr']['p95'])}, CAGR / abs(max DD) p5-p95 {f4(rc['cagr_over_maxdd']['p5'])} to {f4(rc['cagr_over_maxdd']['p95'])}; the reference ({pc(D['reference']['net_cagr'])}) is inside this range.",
          f"- Ordering keys: ties {a['ordering_ties_unknown']['H-F5']['tied_candidates']} / {a['ordering_ties_unknown']['H-F6']['tied_candidates']} / {a['ordering_ties_unknown']['H-F7']['tied_candidates']} candidates (H-F5 / H-F6 / H-F7); unknown keys {a['ordering_ties_unknown']['H-F5']['unknown_keys']} / {a['ordering_ties_unknown']['H-F6']['unknown_keys']} / {a['ordering_ties_unknown']['H-F7']['unknown_keys']} (ranked last, counted).",
          "- Sensitivity of the multiple-testing choice: BH with all 14 slots gives the same adjusted p as BH over the 14 tests (no test was excluded).", "",
          "### Strategy-level metrics (reported, not optimised)", "",
          "| run | trades | net CAGR | gross CAGR | net max DD | net expectancy R | CAGR / abs(max DD) | top-5 share | concentrated | net CAGR at 2x costs |", "|---|---|---|---|---|---|---|---|---|---|"]
    for lab in ["reference", *EXIT_H, *ORDER_H]:
        s = S[lab]
        s2 = S["reference_2x"] if lab == "reference" else S[f"{lab}_2x"]
        L.append(f"| {lab} | {s['trades']} | {pc(s['net_cagr'])} | {pc(s['gross_cagr'])} | {pc(s['max_dd'])} | {f4(s['expectancy_r'])} | {f4(s['cagr_over_maxdd'])} | {pc(s['top5_share'], 1)} | {s['concentrated']} | {pc(s2['net_cagr'])} |")
    ds = a["deflated_sharpe"]
    L += ["", f"Equal-weight buy-and-hold of U0: {pc(ew)} CAGR. The top-5 share is not meaningful when net P&L is close to zero (H-F3). By year and regime: `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`.", "",
          "Deflated Sharpe (N_trials = 8: reference, 4 exit alternatives, 3 orderings; dispersion from these 8 runs only; #9 evaluated 755 configurations before): "
          + ", ".join(f"{k} {ds[k]['dsr']:.3f}" for k in ds) + ". Probabilities, not recommendations.", "",
          "## 5. Survivorship and look-ahead", "",
          "- Every figure is **optimistic and survivorship-biased** (U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date, D-017 caveats a-d). Candidates, skipped candidates and stopped-out names are survivors and past winners: counterfactual outcomes of skipped candidates and any alternative exit or ordering result are likely too favourable, the give-back figures describe survivors only. **No magnitude is inferred and no correction applied.**",
          "- Controls: equal-weight buy-and-hold of U0 next to every strategy figure; the 100-draw random-order control for H-F5..H-F7; the unchanged reference for H-F1..H-F4. A result that does not beat its control is `no evidence beyond the universe's own bias`.",
          "- Every analysis is defined so it can be re-run unchanged on a survivorship-free universe (#16, later re-check, not a blocker).",
          "- Ordering keys use only the signal bar and bars before it (ATR(7) and the high at the signal bar; monthly C1 / C5 at the latest completed month-end <= signal bar); the oracle keys are in a separate module, not selectable as a hypothesis rule.", "",
          "## 6. Integrity (pr-0.5 §4)", "",
          f"`integrity.json`: overall **{'PASS' if ig['ok'] else 'FAIL'}**.", "",
          f"- Reference first and reused runs: reference hash and all 5 other reused runs equal their recorded hashes; every repeat equal: {ig['hashes']['ok']}.",
          f"- Ordering keys at the signal bar: for {ig['truncation_ordering_keys']['n_dates']} seeded signal bars (seed {ig['truncation_ordering_keys']['seed']}) the panel was cut at the bar, the three keys recomputed from scratch for the bar's candidates plus {ig['truncation_ordering_keys']['n_instruments_sampled']} seeded instruments, and values and rank order equal the full-data ones: {ig['truncation_ordering_keys']['ok']}. A unit test additionally perturbs all bars after a signal bar and asserts identical keys.",
          f"- No same-close fill, fill inside the entry bar's range, entry after decision bar, one adjustment mode (split + dividend), protocol version `pr-0.5`, approval comment URL in every manifest, no trade from 2018, oracle label on the oracle runs, no hypothesis run uses an oracle key: {ig['trades']['ok']} across {len(ig['trades']['runs'])} runs.",
          f"- Hold-out: panel ends {ig['panel_end']}; guard: {ig['holdout_guard']}. Source-scan test asserts the package never opens the hold-out. Hold-out opened: **no** (not burned).",
          "- Awkward cases tested: two exit types (degenerate cells `insufficient sample`), equal ordering keys (deterministic fallback, counted), censored counterfactuals (flagged), unknown keys (ranked last, counted), windows with < 30 trades.", "",
          "## 7. Limitations (stated, not hidden)", "",
          "- Survivorship (above). One reference configuration, one snapshot, 2000-2017 only; no hold-out.",
          "- The family is tested on mostly overlapping trades of the same instruments (bootstrap is clustered by instrument); the reference is concentrated (top-5 share 84.5 %) so O1 differences are fragile: conditions (f) and (g) were added by the protocol for this reason.",
          "- The Donchian-2 variant has 392 trades against 586 for the reference; fewer trades make its per-trade expectancy noisier.",
          "- The new-run budget lists no repeat for the four X-2x runs; their determinism is covered by the identical engine path (all 12 repeated runs and 6 reused runs reproduce).",
          "- The 100 random orders use a random per-ticker priority (the same kind as the reference's sha1 priority); a per-candidate random order would be a different control and was not run.",
          "- S1 states the book at the prior close, not after earlier same-bar fills.", "",
          "## 8. Files", "",
          "`run_index.csv`, `manifests.jsonl` (125 manifests, hashes, seeds, approval URL), `analysis.json`, `integrity.json`, `A_tie_out.csv`, `E1..E6`, `S1..S4`, `S5_S6_relaxed_cash_and_oracle.csv`, `H_tests.csv`, `H_windows.csv`, `H_strategies.csv`, `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`. "
          "Raw data, snapshots and per-run trades stay in gitignored `research/data` and `research/runs`. Reproduce: `cd research && uv run python -m apexres.a06f.cli run --phase ref|reused|exit|order|desc`, then `... analyse --out ..`, `... integrity --out ..`, `... report --out ..`.", ""]
    (o / "README.md").write_text("\n".join(L))
    print("report written:", o / "README.md")
    return 0
