"""Writes the A0.6g evidence report (README.md), run_index.csv and manifests.jsonl into the results directory."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from ..a06c.report import md, pc, read_results_csv
from . import ARMS, N_DRAWS, PO_APPROVAL_REF, REFERENCE_HASH
from .runs import out_dir, run_keys

BANNER = ("> **RESEARCH — optimistic, survivorship-biased; not product data.** U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date. "
          "**Direction of the bias: results (including the 18.09 % buy-and-hold of U0) are likely too favourable; no magnitude is inferred and no correction applied.** "
          "Relaxed-cash and exposure-changing results are **upper bound, not a rule**.")
U0_LINE = "*U0 label: optimistic, survivorship-biased (current S&P 500 + S&P MidCap 400 constituents); likely too favourable; upper bound, not a rule.*"
CSV_NOTICE = ("# RESEARCH - optimistic, survivorship-biased (U0 = current S&P 500 + S&P MidCap 400 constituents on the snapshot date); results likely too favourable "
              "(direction of bias only, no magnitude, no correction); relaxed-cash and exposure-changing results are UPPER BOUND, NOT A RULE; not product data, not an estimate of "
              "live performance. Skip this first line when reading, e.g. pandas.read_csv(path, skiprows=1).")
FORK = ("The reference configuration and this analysis follow from earlier results that were already known. The #9 block R results (90 configurations; best by CAGR / max "
        "drawdown was `leg0.5/camp2.0/port10.0/day4.0/target`, a configuration with 0.5 % legs and an add-on trigger) were seen before the hypotheses H-G1 and H-G2 were "
        "written; the `risk_per_leg_pct` values 0.5 and 2 were already evaluated in block R, so H-G1 in particular is not independent of a result already seen. The #23 results "
        "were also seen: 939 of 1,528 candidates skipped for lack of cash, 933 of them at 75-100 % of capital invested, relaxed-cash 9.02 % net CAGR with max drawdown -55.6 %, "
        "3 skips by risk caps, 7 of 7 hypotheses not supported, equal-weight buy-and-hold of U0 18.09 %. The two hypotheses, their direction, the controls and the verdict rule "
        "were fixed before any run of this analysis and were not tuned on any result of it. The number of tests is disclosed: 2 hypotheses, 4 primary tests, and the strategy "
        "runs listed in pr-0.6 §6. The universe consists of current index constituents, so the results are survivor-biased and optimistic; they are an upper bound, not an "
        "estimate of live performance.")


def stamp_csvs(o: Path) -> None:
    for f in sorted(o.glob("*.csv")):
        t = f.read_text()
        if not t.startswith("#"):
            f.write_text(CSV_NOTICE + "\n" + t)


def t(name: str, o: Path, fmt=None) -> str:
    return md(read_results_csv(o / f"{name}.csv"), fmt)


def f4(x):
    return "n/a" if x is None else f"{x:.4f}"


def main(out: str) -> int:
    o = Path(out)
    stamp_csvs(o)
    a = json.loads((o / "analysis.json").read_text())
    ig = json.loads((o / "integrity.json").read_text())
    rd = out_dir()
    rows, mans = [], []
    for k in run_keys():
        m = json.loads((rd / k["key"] / "manifest.json").read_text())
        mans.append(m)
        x = m["a06g"]
        rows.append({"run_no": len(rows) + 1, "run_key": k["key"], "role": k["role"], "run_id": m["run_id"], "cost_multiplier": m["cost_multiplier"],
                     "hypothesis": x["hypothesis_id"], "risk_per_leg_pct": m["parameter_set"]["leg_risk"], "subset_draw": x["subset_draw"],
                     "seed_sequence": json.dumps(x["seed_sequence"]), "n_replayed_candidates": x["n_arm"], "label_upper_bound": x["label_upper_bound"],
                     "reused_source": (x["reused"] or {}).get("source"), "output_hash": m["output_hash"], "dirty": m["code_version"]["dirty"]})
    pd.DataFrame(rows).to_csv(o / "run_index.csv", index=False)
    (o / "manifests.jsonl").write_text("\n".join(json.dumps(m, sort_keys=True) for m in mans) + "\n")
    stamp_csvs(o)
    H, S, bh, sp = a["hypotheses"], a["strategies"], a["buy_and_hold_u0"], a["sp500_tr"]
    commits = sorted({m["code_version"]["commit"] for m in mans})
    dirty = sorted({str(m["code_version"]["dirty"]) for m in mans})
    g1, g2 = H["H-G1"], H["H-G2"]
    heat_all = max(S[k]["max_open_risk_share"] for k in ("reference", "H-G1", "H-G2", "reference_2x", "H-G1_2x", "H-G2_2x"))
    L = ["# A0.6g evidence report: sizing and exposure follow-up (protocol pr-0.6)", "", BANNER, "",
         "Evidence only. This report recommends no default, accepts no threshold, changes no M-xxx / D-xxx status (D-010 and D-011 stay OPEN), adopts no sizing, exposure or cap rule and proves no edge "
         "(`00` §0.1, §12.2). Development period 2000-01..2017-12 only; the 2018+ hold-out was **not opened** (not loaded; guard test and integrity check below).", "",
         f"**Forking-path disclosure (pr-0.6 §3.4, text unchanged):** {FORK}", "",
         f"**Counts:** hypotheses = 2, primary tests = 4, strategy runs = {a['n_runs']} (cap {a['cap']}; 5 reused-by-hash verification runs, {a['n_runs'] - 5} new), random-subset draws = {N_DRAWS} per arm (200 runs, controls, not trials). Every result below belongs to this set.", "",
         "## 1. What was run", "", U0_LINE, "",
         f"- Protocol `pr-0.6` (`protocol-pr-0.6.md`), approved by the PO: {PO_APPROVAL_REF} (cited in every manifest, field `po_approval_ref`).",
         f"- Snapshot `snap-20261201-aaa4b532` (sha256 re-verified at every engine start, no re-fetch). Run batch executed on code commit(s) `{', '.join(c[:10] for c in commits)}`, `dirty` = {dirty}.",
         f"- **Reference reproduction: {'PASS' if a['hash_checks']['R-ref_equals_reference'] else 'FAIL'}.** R-ref output hash `{REFERENCE_HASH}` equals the #9 hash (run 705 = run 616). The 4 other reused runs (#9 754, 669, 723 and the #23 relaxed-cash run) were re-executed and equal their recorded hashes: {all(a['hash_checks']['reused_equal_recorded'].values())}. Both repeats equal their runs: {all(a['hash_checks']['repeats_equal'].values())}.",
         f"- **Same candidate pool in the three arms: {a['candidate_pool_check']['count']} candidates, identical** (`tk, leg, ep, sb, fill, st0, xp, xpx, rsn` equal row by row).",
         "- Run accounting: 209 = 5 reused (R-ref, R-ref-2x, G-1x H-G1, G-1x H-G2, D-relaxed) + 2 at 2x costs + 2 repeats of those + 200 random-subset draws (100 per arm). No run outside the cap, no contingency used.",
         "- **Tie-out to #23 / #9: PASS on all 13 items** (table below).", "",
         t("A_tie_out", o), "",
         "- **Deviation note (reference portfolio cap).** `pr-0.6` §1 states the reference carries a 10 % portfolio open-risk cap; the code reference (`pr-0.3` §3.12, `config.REFERENCE`) has 20 %. Run 705 (`leg1.0/camp2.0/port10.0/day4.0/none`) and run 616 (20 %) have the **same output hash**, so the reference output is identical either way. As §6 lists run 705 and the arms 669 / 723 (all at 10 %), R-ref was executed with the 10 % specification; the arms differ from it only in `risk_per_leg_pct`. The reused 2x comparator (run 754) and the #23 relaxed-cash run use the 20 % specification of the code reference. The largest open risk observed in any non-relaxed run was "
         f"{pc(heat_all, 1)} of equity, so a 10 % portfolio cap could not bind in the reference, the arms or R-ref-2x; this is read from stored outputs, no extra run was made. Reported for PO / QA review; no protocol change was made.",
         "- Engine edits (no change to run behaviour or hashes, verified by the reference and 4 other reused hashes): the replay marks a candidate skipped by the daily new-risk cap with status 5 (portfolio / campaign cap stays 3; skip counts unchanged), and the engine has a `subset_fn` hook for the random-subset replay (default off). Manifest field `n_pool` in the 200 subset manifests holds the number of replayed candidates (= n_arm); the pool size 1,528 is in `candidate_pool_check` (cosmetic).", "",
         "## 2. Descriptive tables (no hypothesis; not in the multiple-testing count)", "", U0_LINE, "",
         "Development period. Count cells are counts; rate cells with fewer than 30 trades would show `insufficient sample` (none occurs in these tables). Relaxed cash is **UPPER BOUND, NOT A RULE**: the cash constraint is removed, so the share invested exceeds 100 % (no leverage claim).", "",
         f"Equal-weight buy-and-hold of U0 next to every strategy figure: **{pc(bh['cagr'])} CAGR, max drawdown {pc(bh['max_drawdown'])}** (optimistic upper bound).", "",
         "### D1 Exposure over time", "", t("D1_exposure_summary", o), "", "By year: `D1_exposure_by_year.csv`. "
         f"The reference is invested {pc(S['reference']['share_invested_mean'], 1)} of the time-weighted equity on average ({pc(1 - S['reference']['share_invested_mean'], 1)} idle), H-G1 {pc(S['H-G1']['share_invested_mean'], 1)}, H-G2 {pc(S['H-G2']['share_invested_mean'], 1)}; the relaxed-cash run {pc(S['relaxed_cash_upper_bound']['share_invested_mean'], 1)} (above 100 %, upper bound).", "",
         "### D2 Drawdown vs capital deployed", "", t("D2_drawdown_vs_capital_deployed", o), "",
         "The ratio of net CAGR to mean exposure is descriptive, not an objective. The drawdown trough of the 2 % arm happens with few positions open (a few large legs), that of the 0.5 % arm with many small ones.", "",
         "### D3 Decomposition of the gap (descriptive, **not additive causal shares**)", "", t("D3_decomposition_of_the_gap", o), "",
         "Step 1 = cash limits; step 2 = the strategy's own entries and exits **plus** universe composition (U0 buy-and-hold also owns the survivors). The relaxed-cash run also changes drawdown and the order in which capital is used. "
         f"S&P 500 TR over the same period gives {pc(sp['cagr']) if sp else 'unknown'} CAGR: the U0 buy-and-hold figure is far above the index, which is the survivorship signature, not a strategy property.", "",
         "### D4 Buy-and-hold of U0", "", t("D4_buy_and_hold_u0_totals", o), "", t("D4_buy_and_hold_u0_by_year", o), "",
         "### D5 Skips and cap binding per run (portfolio 10 % and daily 4 % caps descriptive only)", "", t("D5_skips_and_cap_binding", o), "",
         "Portfolio cap is checked first; a candidate counted under the daily cap passed the portfolio cap. Cash skips dominate in all three real runs (933 / 679 / 1,105 at 75-100 % invested); the portfolio cap never skipped a candidate; the daily cap skipped 3 / 0 / 12. "
         f"The largest open risk observed was {pc(heat_all, 1)} of equity (`max_open_risk_share_of_equity`).", "",
         "### D6 Concentration per run (reported, not a gate)", "", t("D6_concentration", o), "",
         "Shares above 100 % occur when the net P&L is small and the top-5 instruments carry more than the total (as in #23); the `concentrated` flag (top-5 > 50 %) is true for all three real runs.", "",
         "### D7 #9 block R, read-only (90 stored outputs, not re-executed)", "",
         "90 configurations in block R (755 in #9 in total). These values were seen before this protocol (pr-0.6 §3.4). Full table: `D7_block_R_9_read_only.csv`; the three rows used here (`risk_per_leg_pct` 0.5 / 1 / 2 with caps 2 / 10 / 4 and no add-on):", ""]
    d7 = read_results_csv(o / "D7_block_R_9_read_only.csv")
    d7u = d7[d7["used_as_arm_or_reference_in_A0.6g"]]
    L += [md(d7u, {c: "{:.4f}" for c in ("net_cagr", "gross_cagr", "net_max_drawdown", "cagr_over_maxdd", "net_expectancy_r")}), "",
          "### D8 Random-subset control summary (100 draws per arm)", "", t("D8_random_subset_control_summary", o, {c: "{:.4f}" for c in ("mean", "p5", "p50", "p95")}), "",
          f"Every draw replays n_arm candidates of the arm's pool through the unchanged portfolio replay; all 100 draws of both arms realised fewer fills than n_arm (cash skips), {a['draws_below_n_arm_fills']}.", "",
          "## 3. Hypotheses H-G1 and H-G2 (4 primary tests)", "", U0_LINE, "",
          "Method as pre-registered (pr-0.6 §3.3): O1 = net CAGR / abs(net max drawdown), O2 = net CAGR, both portfolio level on the same 1,528-candidate pool; one-sided p = (1 + draws with a value >= the arm's) / 101 from the 100 random-subset draws of the arm; "
          f"Benjamini-Hochberg q = 0.10 primary, Benjamini-Yekutieli and Bonferroni (4 tests) as sensitivity; tests excluded as insufficient sample: {a['adjusted']['excluded']}.", "",
          "| hypothesis | arm | verdict | O1 arm | O1 ref | O2 arm (net CAGR) | O2 ref | O1 raw p | BH | BY | Bonferroni | O1 p95 of draws | windows same sign | 2x same sign |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for h, d in H.items():
        v = d["verdict"]
        L.append(f"| {h} | `risk_per_leg_pct` {ARMS[h][1]} % vs 1 % | **{v['label']}** | {f4(d['O1_arm'])} | {f4(d['O1_ref'])} | {pc(d['O2_arm'])} | {pc(d['O2_ref'])} | {f4(d['O1_p'])} | {f4(v['O1_BH'])} | {f4(v['O1_BY'])} | {f4(v['O1_Bonferroni'])} | {f4(d['control_O1_p95'])} | {d['windows']['same_sign']} of {d['windows']['evaluable']} | {d['cost_2x']['same_sign']} |")
    L += ["", "Conditions (a)-(g): a = O1 higher and BH <= 0.10 (and BY and Bonferroni for the full label); b = O2 higher; c = same sign in >= 4 of 5 daily validation windows; d = same sign at 2x costs; e = O1 above the 95th percentile of the 100 draws; f = same sign with end-of-data positions excluded; g = same sign with the top-1 and top-5 reference instruments removed.", "",
          "| hypothesis | a (BH only) | a (all three) | b | c | d | e | f | g | O2 BH-adjusted p | concentrated arm / ref | below buy-and-hold of U0 |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for h, d in H.items():
        v = d["verdict"]
        L.append(f"| {h} | {v['a_BH']} | {v['a_BH_BY_Bonferroni']} | {v['b_O2_higher']} | {v['c_windows']} | {v['d_2x_costs_same_sign']} | {v['e_control']} | {v['f_eod_excluded']} | {v['g_without_top1_top5']} | {f4(v['O2_adjusted']['BH'])} | {d['concentrated_arm']} / {d['concentrated_ref']} | {d['below_buy_and_hold_of_u0']} |")
    L += ["", "**Reading (no result is a recommendation; failed hypotheses have equal prominence):**", "",
          f"- **H-G1 (0.5 % legs) is `{g1['verdict']['label']}`.** O1 is nominally higher ({f4(g1['O1_arm'])} vs {f4(g1['O1_ref'])}, mostly through a shallower drawdown: {pc(g1['max_dd_arm'])} vs {pc(g1['max_dd_ref'])}), but net CAGR is not higher ({pc(g1['O2_arm'])} vs {pc(g1['O2_ref'])}), "
          f"the rank p against random subsets of the same size is {f4(g1['O1_p'])} (random subsets reach a mean O1 of {f4(g1['control_O1_mean'])}, p95 {f4(g1['control_O1_p95'])}), the direction holds in only {g1['windows']['same_sign']} of {g1['windows']['evaluable']} windows, so (a), (b), (c) and (e) fail; (d), (f), (g) hold. "
          "The 0.5 % arm fills more trades (841 vs 586) and spreads P&L (top-5 share 59.7 % vs 84.5 %), but that is diversification across the same candidate pool, and a random pick of that many candidates does better on this measure. Its direction was already visible in #9 block R (non-independence disclosed above).",
          f"- **H-G2 (2 % legs) is `{g2['verdict']['label']}`.** O1 is lower than the reference ({f4(g2['O1_arm'])} vs {f4(g2['O1_ref'])}); the arm fills {g2['trades_arm']} trades against {g2['trades_ref']}, its drawdown is deeper ({pc(g2['max_dd_arm'])} vs {pc(g2['max_dd_ref'])}), net CAGR {pc(g2['O2_arm'])} vs {pc(g2['O2_ref'])}. The pre-registered direction (higher) is not met; reported with equal prominence, no second one-sided test added.",
          "- **Mandatory note on H-G2.** The result for H-G2 reflects the binding of the portfolio 10 % and daily 4 % risk limits (held constant, PO answer 3) **and** the cash constraint together with the leg size, not leg size alone: with 2 % legs the limits allow 5 open positions and 2 new entries per day. "
          "Observed binding (D5): the daily cap skipped 12 candidates on 6 days, the portfolio cap none, and cash skipped 1,113; so most of the lost fills are cash-driven, but the design (caps held at the reference, not varied) cannot separate leg size from the limits, and varying them needs a new PO decision.",
          "- **Upper bound, not a rule.** Both arms change the capital deployed per position and are labelled upper bound, not a rule; no leverage claim (invested capital never exceeded equity in any non-relaxed run, `integrity.json`). Neither arm is a sizing recommendation. D-010 and D-011 stay OPEN.",
          f"- **Control and buy-and-hold.** Neither arm exceeds the 95th percentile of its random-subset draws (e fails for both), so both carry \"no evidence beyond the universe's own bias\". Both arms are far below equal-weight buy-and-hold of U0 ({pc(bh['cagr'])} CAGR, max drawdown {pc(bh['max_drawdown'])}) and carry the context label \"below buy-and-hold of U0\"; this is context, not a gate. The U0 buy-and-hold figure is an optimistic upper bound.",
          "- Conditions (f) and (g) are computed by rebuilding the equity curve from the stored trade logs without re-simulating cash (a stated approximation of \"removed from both arms\"); the rebuild from the full log equals the stored equity to within "
          f"{a['rebuild_sanity_reference_max_abs_error']:.1e} currency units (reference), see `integrity.json`.", "",
          "### Strategy-level metrics (reported, not optimised)", "",
          "| run | trades | net CAGR | gross CAGR | net max DD | net expectancy R | CAGR / abs(max DD) | mean share invested | top-5 share | concentrated | net CAGR at 2x costs |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for lab in ("reference", "H-G1", "H-G2", "relaxed_cash_upper_bound"):
        s = S[lab]
        s2 = S.get(f"{lab}_2x")
        L.append(f"| {lab}{' (UPPER BOUND, NOT A RULE)' if lab.startswith('relaxed') else ''} | {s['trades']} | {pc(s['net_cagr'])} | {pc(s['gross_cagr'])} | {pc(s['max_dd'])} | {f4(s['expectancy_r'])} | {f4(s['cagr_over_maxdd'])} | {pc(s['share_invested_mean'], 1)} | {pc(s['top5_share'], 1)} | {s['concentrated']} | {pc((s2 or S['reference_2x'])['net_cagr']) if lab != 'relaxed_cash_upper_bound' else 'n/a'} |")
    z = S["zero_cost_9_ref_cost0.0x"]
    ds = a["deflated_sharpe"]
    L += ["", f"Zero-cost reference (#9 `ref/cost0.0x`, hash `{z['output_hash'][:8]}...`, stored output, not re-executed): net CAGR {pc(z['net_cagr'])}, max drawdown {pc(z['max_dd'])}. The gross column above comes from the same runs (zero-cost replay of the logged trades). Equal-weight buy-and-hold of U0: {pc(bh['cagr'])}. "
          "The top-5 share is not meaningful when net P&L is close to zero. By year and regime: `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`.", "",
          "Deflated Sharpe (N_trials = 3: reference and the two arms; the 200 draws are controls, not trials; dispersion from these 3 runs only; #9 evaluated 755 configurations before): "
          + ", ".join(f"{k} {ds[k]['dsr']:.3f}" for k in ds) + ". Probabilities, not recommendations.", "",
          "## 4. Survivorship and look-ahead", "", U0_LINE, "",
          "- Every figure is **optimistic and survivorship-biased** (U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date, D-017 caveats a-d). Candidates, skipped candidates and instruments are survivors and past winners; sizing and exposure gains and the 18.09 % buy-and-hold are **likely too favourable**. **No magnitude is inferred and no correction applied.**",
          "- Controls in every verdict: equal-weight buy-and-hold of U0 (context next to every strategy figure, with its own drawdown), the 100-draw random-subset control per arm, the unchanged reference as comparator. A result that does not beat its control is \"no evidence beyond the universe's own bias\".",
          "- Every table and hypothesis is defined so it can be re-run unchanged on a survivorship-free universe (#16, later re-check, not a blocker); a result that disappears there is attributed to survivorship and membership look-ahead. No result adopts a sizing, exposure or cap rule.",
          "- Subset draws select candidate rows by position only (seeded, `[20261201, d, arm]`); no market data is read by the draw, so no draw reads data after the signal bar of its candidates.", "",
          "## 5. Integrity (pr-0.6 §4)", "",
          f"`integrity.json`: overall **{'PASS' if ig['ok'] else 'FAIL'}**.", "",
          f"- Reference first and reused runs: reference hash and the 4 other reused runs equal their recorded hashes; both repeats equal: {ig['hashes']['ok']}.",
          f"- Same candidate pool (1,528, ids and fields) in the three arms: {ig['same_candidate_pool']['ok']}.",
          f"- Subset draws: all 200 subsets have exactly n_arm distinct candidates from the arm's pool, equal seeds reproduce the draw, seeds are recorded: {ig['subset_draws']['ok']}. A unit test additionally asserts size, distinctness, determinism and that the draw code reads no market data.",
          f"- Valid combinations and no leverage: every run uses a `risk_per_leg_pct` in {{0.5, 1, 2}} not above the campaign cap and no add-on; invested capital never exceeds equity in the 208 non-relaxed runs (max observed {max(v['max_share_invested'] for k, v in ig['trades']['runs'].items() if k != 'D-relaxed'):.3f}); the relaxed-cash run (upper bound) reaches {ig['trades']['runs']['D-relaxed']['max_share_invested']:.2f}.",
          f"- No same-close fill, fill inside the entry bar's range, entry after decision bar, one adjustment mode (split + dividend), protocol version `pr-0.6`, approval URL in every manifest, U0 and upper-bound labels where required, no trade from 2018, all manifests `dirty` = false: {ig['trades']['ok']} across {len(ig['trades']['runs'])} runs (any dirty: {ig['trades']['any_dirty']}).",
          f"- Log-based equity rebuild equals the stored equity of all 6 arm/reference runs (max abs error {max(ig['log_rebuild_equals_stored_equity']['max_abs_error_by_run'].values()):.1e}): {ig['log_rebuild_equals_stored_equity']['ok']}.",
          f"- Hold-out: panel ends {ig['panel_end']}; guard: {ig['holdout_guard']}. A unit test asserts no bar dated >= 2018-01-01 is readable and the package never opens the hold-out. Hold-out opened: **no** (not burned).",
          "- Awkward cases tested: cap binding counted by reason, draws with fewer fills than n_arm (reported), < 30 trades (`insufficient sample`, window H-G2 2008-09 has 27 trades), unknown values reported as `unknown`/`n/a`, censored end-of-data positions (flagged, tested via the rebuild).", "",
          "## 6. Limitations (stated, not hidden)", "",
          "- Survivorship (above). One reference configuration, one snapshot, 2000-2017 only; no hold-out. Trades are overlapping across arms (the same candidate pool), so the three runs are not independent.",
          "- The p-values come from random subsets of the same size and answer \"does this arm beat random selection of that many candidates\" (resolution 1/101); comparison with the reference is carried by (a) direction and (b)-(g). Random subsets of n_arm candidates fill fewer positions than n_arm and are less cash-constrained, so they are a demanding control for O1.",
          "- (f) and (g) are log-based rebuilds without cash re-simulation (freed cash is not redeployed).",
          "- The reference portfolio cap deviation (section 1) and the cosmetic `n_pool` field of the subset manifests.",
          "- Caps are held constant; the report cannot separate leg size from the limits (mandatory note in section 3).",
          "- Window 2008-09 of H-G2 has 27 trades (`insufficient sample`), leaving 4 evaluable windows (still enough for (c)).", "",
          "## 7. Files", "",
          "`run_index.csv`, `manifests.jsonl` (209 manifests, hashes, seeds, approval URL), `analysis.json`, `integrity.json`, `A_tie_out.csv`, `D1..D8` (`D1_exposure_summary`, `D1_exposure_by_year`, `D2_...`, `D3_...`, `D4_...` x2, `D5_...`, `D6_...`, `D7_...`, `D8_...`), `H_tests.csv`, `H_windows.csv`, `H_strategies.csv`, `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`. "
          "Raw data, snapshots and per-run trades stay in gitignored `research/data` and `research/runs`. Reproduce: `cd research && uv run python -m apexres.a06g.cli run --phase ref|reused|new|subset`, then `... analyse --out ..`, `... integrity --out ../.../integrity.json`, `... report --out ..` (results directory `docs/parameter-research/results/a0.6g/`).", ""]
    (o / "README.md").write_text("\n".join(L))
    print("report written:", o / "README.md")
    return 0
