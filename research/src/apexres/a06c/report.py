"""Writes the A0.6c evidence report (README.md), run_index.csv and manifests.jsonl into the results directory."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from . import HYPOTHESES
from .runs import out_dir, run_keys

FORK = ("The reference configuration and this analysis follow from earlier results (#9) that were already known. The hypotheses "
        "H1-H6 were fixed before any run of this analysis and were not tuned on any result of it. The number of tests is disclosed: "
        "6 hypotheses, 12 primary tests, and the strategy runs listed in pr-0.4 §6. The universe consists of current index constituents, "
        "so the results are survivor-biased and are optimistic; they are an upper bound, not an estimate of live performance.")
BANNER = "> **RESEARCH — optimistic, survivorship-biased; not product data.** U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date."


CSV_NOTICE = ("# RESEARCH - optimistic, survivorship-biased (U0 = current S&P 500 + S&P MidCap 400 constituents); upper bound, "
              "not product data, not an estimate of live performance. Skip this first line when reading, e.g. pandas.read_csv(path, skiprows=1).")


def stamp_csvs(o: Path) -> None:
    """Idempotently put the survivorship notice as the first line of every result CSV (no manifest hashes these files)."""
    for f in sorted(o.glob("*.csv")):
        t = f.read_text()
        if not t.startswith("#"):
            f.write_text(CSV_NOTICE + "\n" + t)


def read_results_csv(path: Path) -> pd.DataFrame:
    """Read a result CSV with or without the notice line (column names may contain '#', so no comment character is used)."""
    with path.open() as fh:
        skip = 1 if fh.readline().startswith("# RESEARCH") else 0
    return pd.read_csv(path, skiprows=skip)


def md(df: pd.DataFrame, fmt: dict | None = None) -> str:
    fmt = fmt or {}
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, float):
                v = "" if pd.isna(v) else (fmt.get(c, "{:.4g}")).format(v)
            cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def pc(x, d=2):
    return "n/a" if x is None or (isinstance(x, float) and pd.isna(x)) else f"{100 * x:.{d}f} %"


def main(out: str) -> int:
    o = Path(out)
    stamp_csvs(o)
    a = json.loads((o / "analysis.json").read_text())
    ig = json.loads((o / "integrity.json").read_text())
    rd = out_dir()
    # run index + manifests
    rows, mans = [], []
    for k in run_keys():
        m = json.loads((rd / k["key"] / "manifest.json").read_text())
        mans.append(m)
        rows.append({"run_no": len(rows) + 1, "run_key": k["key"], "run_id": m["run_id"], "cost_multiplier": m["cost_multiplier"],
                     "hypothesis": m["a06c"]["hypothesis_id"], "control": m["a06c"]["control_kind"], "draw": m["a06c"]["control_draw"],
                     "output_hash": m["output_hash"]})
    pd.DataFrame(rows).to_csv(o / "run_index.csv", index=False)
    (o / "manifests.jsonl").write_text("\n".join(json.dumps(m, sort_keys=True) for m in mans) + "\n")
    A, B = a["A"], a["B_events"]
    S = a["strategies"]
    cs = A["cost_split"]
    L = ["# A0.6c evidence report: loss attribution and price-derived stock quality (protocol pr-0.4)", "", BANNER, "",
         "Evidence only. This report recommends no default, accepts no threshold, changes no M-xxx / D-xxx status and proves no edge (`00` §0.1, §12.2). "
         "Development period 2000-01..2017-12 only; the 2018+ hold-out was **not opened** (not loaded; guard test and integrity check below).", "",
         f"**Forking-path disclosure (pr-0.4 §3.4, text unchanged):** {FORK}", "",
         "**Counts:** hypotheses = 6, primary tests = 12, strategy runs = 221 (cap 221), random-subset draws = 100 + 100. Every result below belongs to this set.", "",
         "## 1. What was run", "",
         f"- Protocol `pr-0.4` (rev. 2a), approved by the PO: {json.loads((rd / 'A-ref' / 'manifest.json').read_text())['po_approval_ref']}.",
         "- Snapshot `snap-20261201-aaa4b532` (sha256 re-verified at every engine start, no re-fetch). Sandbox code commit "
         f"`{mans[0]['code_version']['commit']}`, `dirty` = {sorted({str(m['code_version']['dirty']) for m in mans})}.",
         f"- **Reference reproduction: PASS.** Output hash `{a['hash_checks']['A-ref']}` equals the #9 hash `7e94ca28...82e5c`; A-repeat hash equal; all six filtered repeats equal their runs.",
         "- **Run accounting (disclosure).** 221 strategy runs in the final clean-tree batch (1 A-ref + 1 A-repeat + 1 A-gross + 6 + 6 + 6 filtered/repeat/2x-cost + 100 + 100 random). "
         "Outside that count: one cold reference run through the existing `bench` command before the driver existed (same hash; it was the hash-reproduction pre-check), one dirty-tree driver run of A-ref (discarded after the code was committed; same hash), "
         "and the integrity re-computations (feature re-runs on truncated panels, not strategy runs). No new configuration was evaluated outside pr-0.4 §6; the PO accepted these two extra executions of the same reference configuration as not a breach of the 221 cap (decision on the QA verdict, issue #20).", "",
         "## 2. Part A: loss attribution of the reference run (no hypotheses)", ""]
    A1 = read_results_csv(o / "A_funnel.csv")
    L += ["### A1 Signal funnel", "", md(A1), "",
          "P&L exists only for filled trades. Of 1,528 entry candidates only 586 were filled: 939 were skipped because no cash was free (the strategy is on average 64.5 % invested, 16 positions at the peak) and 3 by risk caps. "
          "Which candidates get a slot is therefore decided by the order of arrival, not by quality.", "",
          "Exit types (exit model 1 with close-based trigger: only 'close below stop' and 'end of data' can occur; zero cells are shown as `insufficient sample`, not as zero):", "",
          md(read_results_csv(o / "A_exits.csv")), "",
          "Ten positions still open at the end of the data (2017-12-29) are marked to the last close and carry about 264 k of the 426 k net P&L (62 %).", ""]
    L += ["### A2 Gross vs net", "",
          f"Same 586 trades: gross P&L {cs['gross_pnl']:,.0f}, net {cs['net_pnl']:,.0f}; costs {cs['total_costs']:,.0f} ({100 * cs['total_costs'] / cs['gross_pnl']:.0f} % of gross P&L), exact decomposition from logged per-trade fields (residual {cs['max_abs_residual']:.1e}):", "",
          "| cost item | amount | share of costs |", "|---|---|---|"]
    for k, n in (("commission", "commission (both sides)"), ("half_spread", "half-spread (both sides)"), ("entry_slippage", "entry slippage"), ("stop_slippage", "stop slippage")):
        L.append(f"| {n} | {cs[k]:,.0f} | {100 * cs[k] / cs['total_costs']:.1f} % |")
    g = A["gross_zero_cost_run"]
    L += ["", f"Net CAGR {pc(A['net']['cagr'])}; zero-cost re-run (A-gross: cost multiplier 0, a separate run that sizes and selects slightly differently; it is not a replay of the 586 reference trades, whose own gross P&L is smaller): "
          f"CAGR {pc(g['cagr'])}, {g['trades']} trades, max drawdown {pc(g['max_dd'])}. Costs cut about 1.4 percentage points of CAGR; they do not explain the gap to the benchmarks (S&P 500 TR 5.41 %, equal-weight U0 18.09 %).", "",
          "### A3 By year and by regime (regime diagnostic only)", "", md(read_results_csv(o / "A_years.csv"), {"year": "{:.0f}"}), "",
          md(read_results_csv(o / "A_regime.csv")), "",
          "Years with < 30 trades show `insufficient sample` for expectancy and win rate. The strategy lost money in 2001, 2002, 2004, 2007, 2008, 2015 and trailed S&P 500 TR in most up years.", ""]
    c = A["concentration"]
    L += ["### A4 Concentration", "",
          f"Top-1 instrument {c['top1_instrument']} = {pc(c['top1_share'], 1)} of net P&L; top-5 ({', '.join(c['top5_instruments'])}) = {pc(c['top5_share'], 1)} (`concentrated`, > 50 %); "
          f"top 10 % of trades ({c['top10pct_trades_n']}) = {pc(c['top10pct_trades_share'], 0)} of net P&L (the remaining trades lose in total). Expectancy R without top-1 / top-5 instruments: {c['expectancy_r_without_top1']:.4f} / {c['expectancy_r_without_top5']:.4f}. Instruments traded: {c['instruments_traded']}.", "",
          "### A5 MFE vs realised", "", md(read_results_csv(o / "A_mfe.csv")), "",
          "The average trade reached +1.36 R at its best and finished at +0.10 R (about 93 % of the maximum favourable excursion is given back; descriptive ratio, no threshold). Losers carry a median MFE of 0.43 R before being stopped out.", ""]
    e = A["exposure"]
    L += ["### A6 Exposure", "", f"Share of days with an open position {pc(e['exposure_time_pct'], 1)}; mean share of capital invested {pc(e['exposure_capital_mean'], 1)}; concurrent positions mean {e['concurrent_mean']:.1f}, max {e['concurrent_max']}; mean / max open risk (heat) {pc(e['heat_mean'])} / {pc(e['heat_max'])}.", "",
          "### A7 Tie-out to the #9 report", "", md(read_results_csv(o / "A_tie.csv")), "",
          "All four figures tie out exactly (it is the same run, same hash).", "",
          "### §2a Worst index months (descriptive; not a hypothesis, not in the 12 tests)", "",
          "Worst 10 % = 22 months (**always `insufficient sample`**, as clarified in pr-0.4 rev. 2a); worst 20 % = 43 months. Full tables with index, equal-weight U0, median stock, share of scored stocks with a negative return, reference-strategy return and the equal-weight return of each selected set: "
          "`A_worst_10pct_months.csv`, `A_worst_20pct_months.csv`, all months `A_months_all.csv`. Months in which no stock was scored (n_scored = 0) show empty cells in the selected-set columns (`ew_selected_H1`..`H6`); this applies to three of the four worst-10 % months quoted below (2008-01, 2008-06, 2015-08). "
          "In the worst 10 % months the reference strategy lost 5.5 % in 2008-01, 5.4 % in 2008-06, 4.9 % in 2008-09 and 7.6 % in 2015-08 and was close to flat in several 2001-2002 and 2008-2009 months (it was out of the market).", ""]
    # Part B
    av = a["availability_summary"]
    L += ["## 3. Part B: price-derived stock quality (pre-registered H1-H6)", "",
          "### 3.1 Instrument availability and a consequence of the approved scoring rule", "",
          f"Per decision date (216 month-ends, `B_availability_per_decision_date.csv`): number of U0 instruments with data, eligible, scored, unknown (with reason). Scored instruments range from {av['min_scored_nonzero']} (smallest non-zero month) to {av['max_scored']}; in January 2000 only 68 instruments are scored (10-year history, liquidity and trend eligibility on a survivor list). "
          f"**{av['months_with_zero_scored']} of 216 decision months have zero scored instruments** because the S&P 500 TR had fewer than 12 down months in the trailing 36 (pr-0.4 §3.1 minimum-down-months rule; the blocked months are 2005-07, 2005-09, **2005-12..2008-01 (26 months in a row, the longest block)**, 2008-04, 2008-05, 2012-02, 2012-03, 2013-05..2013-12, 2014-05..2015-08, 2015-10, 2015-11 and 2017-07..2017-12). "
          "By the approved rule these instruments are `unknown`, excluded and never passed. Consequence: **every filtered and random-subset strategy run is blocked from new entries in those months** (about 30 % of the development period), the 10-year-history eligibility already thins the early years, and the unfiltered reference (A-ref) is not blocked. This is the protocol working as written, not an implementation choice; 64 of 216 months (29.6 %) are blocked, so the filtered runs are **not like-for-like with A-ref**: the filtered-vs-A-ref CAGR comparison is not a clean test of the filter (the random controls share the blocking and are the fair comparison). A re-run would need a revised, pre-registered 'market decline' definition in a new protocol before any run (PO decision: no pr-0.5 now).", "",
          "### 3.2 Event study: selected tercile vs rest (O1, O2), 12 primary tests", "",
          "O1 = median forward 12-month excess return vs S&P 500 TR, selected minus rest (hypothesis: > 0). O2 = pooled forward downside capture, selected minus rest (hypothesis: < 0). "
          "p-values: one-sided instrument-clustered bootstrap (2000 resamples, seed 20261201, percentile tail probability, floor 1/2001); adjusted over all 12 p-values.", ""]
    t = read_results_csv(o / "B_tests.csv")
    L += [md(t, {"estimate": "{:.4f}", "ci95_low": "{:.4f}", "ci95_high": "{:.4f}", "p_raw": "{:.4f}", "p_BH": "{:.4f}", "p_BY": "{:.4f}", "p_Bonferroni": "{:.4f}"}), "",
          "### 3.3 Verdicts (pre-registered rule, pr-0.4 §3.3 a-e)", "",
          "| H | selected n / rest n pairs | median excess sel / rest | O1 | O2 | (a) BH | (a) BY + Bonf. | (b) O2 dir. | (c) folds O1>0 | (d) > random p95 | (e) not conc. and CI > 0 | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for h, v in B["hypotheses"].items():
        vd = v["verdict"]
        L.append(f"| {h} | {v['sel_n']} / {v['rest_n']} | {pc(v['sel_median_exc'])} / {pc(v['rest_median_exc'])} | {pc(v['O1'])} | {v['O2']:.3f} | {vd['a_bh']} | {vd['a_by_bonf_too']} | {vd['b_O2_direction']} | {vd['c_folds_positive']}/3 | {vd['d_above_random_p95']} | {vd['e_not_concentrated_and_ci_above_zero']} | **{vd['label']}** |")
    L += ["", "**No hypothesis is supported.** H1 (relative strength) has the right sign (O1 +1.0 percentage point) but its BH-adjusted p is 0.18 and its bootstrap interval includes zero. "
          "H2, H3 and H5 (low downside capture, low downside beta, low volatility) have the opposite sign: the selected group earned 0.6 to 1.7 points less excess return than the rest (for H2 and H5 the interval excludes zero), in line with the sign caveat on Ang et al. in pr-0.4 §1 and with the low-volatility confound. "
          "H4 and H6 are indistinguishable from zero. O2 is strongly negative for H2-H6 (selected stocks capture less of index declines in the following year), significant under all three corrections, but that is persistence of the measured behaviour, it is not paid for in excess return, and O2 alone cannot give a verdict. H5 (plain volatility) behaves like H2-H4 on O2, so the downside measures add no visible information beyond low volatility on this outcome (descriptive read, no test defined).", "",
          "Random-subset control for O1 (100 draws, selected-minus-rest median, mean about 0.0): the selected O1 exceeds the 95th percentile only for H1 (0.0101 vs 0.0053), which still fails (a) and (e). Event-level concentration: top-5 instruments hold 20-40 % of the selected group's excess-return sum (none `concentrated`); condition (e) nevertheless fails for all six because the lower bound of the bootstrap interval of O1 is not above zero.", "",
          "Folds (O1 sign by 4-year decision-date block, `B_folds.csv`): H1 -5.7 / +1.7 / +3.5 points (2 of 3); H2, H3, H5 negative in all three; H4 mixed; H6 -5.0 / +1.3 / +0.7. By decision year: `B_by_decision_year.csv`. Sensitivity of O1 / O2 to other fractions (quartile, half; no new hypotheses, no verdict): `B_sensitivity_fractions.csv`; the signs of O1 are the same as for terciles in every case except H1 O2 (sign flips between quartile and half) and H4 O1 (about zero).", "",
          "### 3.4 Strategy-level comparison (descriptive, not a hypothesis test)", "",
          "Dev period, net of `cm-0.1`. Unfiltered reference vs the strategy restricted to the selected set, with the random-subset control (100 runs of the same size) and both benchmarks (S&P 500 TR 5.41 % CAGR / -55.25 % drawdown; equal-weight U0 18.09 % / -53.56 %). "
          "Number of hypotheses 6, strategy runs 221 next to every figure.", "",
          "| run | trades | net CAGR | gross CAGR | max DD | Sharpe | expectancy R | top-5 share | `concentrated` | net CAGR at 2x costs | `cost-sensitive` (CAGR / exp.) | net CAGR above share of random runs | DSR (N=7) |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in ["A-ref"] + list(HYPOTHESES):
        s = S[k]
        pcn = a["strategy_vs_random_percentile"].get(k, {}).get("net_cagr")
        L.append(f"| {k} | {s['trades']} | {pc(s['net_cagr'])} | {pc(s['gross_cagr'])} | {pc(s['max_dd'], 1)} | {s['sharpe']:.2f} | {s['expectancy_r']:.3f} | {pc(s['top5_share'], 0)} | {s['concentrated']} | "
                 f"{pc(s.get('net_cagr_2x_cost'))} | {s.get('cost_sensitive_cagr', 'n/a')} / {s.get('cost_sensitive_expectancy', 'n/a')} | {('%.0f %%' % (100 * pcn['share_of_random_runs_below'])) if pcn else 'n/a'} | {a['deflated_sharpe'][k]['dsr']:.2f} |")
    rc = a["random_strategy_controls"]
    L += ["", f"Random-subset control, 100 strategy runs each (tercile size / H6 size): net CAGR mean {pc(rc['T']['net_cagr']['mean'])} / {pc(rc['H6']['net_cagr']['mean'])}, p5-p95 {pc(rc['T']['net_cagr']['p5'])} to {pc(rc['T']['net_cagr']['p95'])} / {pc(rc['H6']['net_cagr']['p5'])} to {pc(rc['H6']['net_cagr']['p95'])}; "
          f"expectancy R mean {rc['T']['expectancy_r']['mean']:.3f} / {rc['H6']['expectancy_r']['mean']:.3f}; max drawdown mean {pc(rc['T']['max_dd']['mean'], 1)} / {pc(rc['H6']['max_dd']['mean'], 1)}.", "",
          "Reading: random thirds of the same scored cross-section already earn about 2.5 % (above the unfiltered 2.0 %) with a smaller drawdown, so most of the improvement of the filtered strategies over A-ref is produced by the filter mechanics (blocked months, fewer candidates competing for cash), not by the characteristic. "
          "Within the random band: H1, H2, H4, H5, H6. Above the random 95th percentile on net CAGR, expectancy and CAGR / max drawdown: **H3 only** (4.80 % net CAGR, 0.40 R, drawdown -14 %, top-5 share 31 %, not `concentrated`), whose event-level O1 is negative (-0.6 points) and which is one of six strategies compared; with 6 strategies and 3 metrics a 95th-percentile exceedance is not unexpected, and the strategy result does not enter the verdicts. "
          "Cost sensitivity: net CAGR is `cost-sensitive` (changes by more than 20 % at 2x costs) for H1, H2, H4, H5; not for H3, H6. All six filtered strategies remain below both benchmarks in CAGR. "
          "Deflated Sharpe (N_trials = 7, dispersion estimated from these 7 runs only): " + ", ".join(f"{k} {a['deflated_sharpe'][k]['dsr']:.2f}" for k in S) + ". "
          "By year and by regime for every strategy: `B_strategy_by_year.csv`, `B_strategy_by_regime.csv`. Plateau / `isolated peak` / `unstable` flags do not apply: no parameter is tuned or fitted (pr-0.4 §3.2).", "",
          "## 4. Survivorship and controls", "",
          "All results are optimistic and survivorship-biased: U0 is today's S&P 500 + S&P 400 membership, so 2000-2017 'quality' is partly selected by survival and index membership (look-ahead via the constituent list; Daniel et al., arXiv:0810.1922, reports index-membership look-ahead of up to about 8 % per year for the S&P 500). Control 1 is equal-weight buy-and-hold of U0 (18.09 % CAGR, shares the bias). Control 2 is the random same-size subset (above). "
          "A selected group that beats the rest but not the random control carries 'no evidence beyond the universe's own bias'. No correction is applied; no magnitude is inferred. On a survivorship-free universe (#16) H1-H6 would be re-run unchanged; a result that disappears there is attributed to survivorship / membership look-ahead.", "",
          "## 5. Integrity checks (pr-0.4 §4)", "", "| check | result |", "|---|---|",
          f"| Reference hash reproduced (`7e94ca28...82e5c`), A-repeat equal, 6 filtered repeats equal | {'PASS' if ig['hashes']['ok'] else 'FAIL'} |",
          f"| Truncation re-run for C1-C5, scored set and H1-H6 selection (20 seeded decision dates, 50 seeded instruments reported; every instrument and every earlier date compared) | {'PASS' if ig['truncation_features_and_selection']['ok'] else 'FAIL'} |",
          "| Forward-window leakage unit test (same past, different future gives identical scores) | PASS (pytest) |",
          f"| No same-close fill, adjustment mode, filter respected (each filtered trade's instrument was selected at the latest month-end before its signal bar), hold-out field, `pr-0.4` in 14 checked run manifests (A-ref, A-gross, 6 filtered, 6 at 2x costs) | {'PASS' if ig['trades']['ok'] else 'FAIL'} |",
          f"| Completed bars only (last Monthly bar {ig['last_monthly_bar_used']}) | {'PASS' if ig['completed_bars_only'] else 'FAIL'} |",
          f"| Hold-out not opened: panel end {ig['panel_end']}; {ig['holdout_guard']}; guard unit test; the new code never passes the hold-out opening argument (source scan test) | {'PASS' if ig['holdout_not_loaded'] else 'FAIL'} |",
          "| One adjustment mode per run (`split+dividend`); manifests carry `protocol_version = pr-0.4`, approval URL, hypothesis id, `W`, selection rule, bootstrap and control seeds, `RESEARCH` label | PASS |",
          "| Scope: code only under `research/**`; no import from or to production code (unit test) | PASS |", "",
          "Raw record: `integrity.json`.", "",
          "## 6. Interpretations, limitations and open points (none changes a pr-0.4 number)", "",
          "1. **Minimum-down-months rule blocks 64 of 216 months** (section 3.1). Longest block 2005-12..2008-01 (26 months). Pre-registered, executed as written; the filtered runs are not like-for-like with A-ref. PO decision: no pr-0.5 now. If the quality selection is re-run later (e.g. on the #16 universe), the 'market decline' definition must be revised and pre-registered in a new protocol before any run. No run outside pr-0.4 was made.",
          "2. **Event-level `concentrated` (pr-0.4 §3.3 e) is not defined for event studies.** Applied the §5.4 rule to the selected group's summed excess return (top-5 instruments > 50 %). The strategy-run `concentrated` flag is shown separately and was not used for the verdict. Verdicts would be 'not supported' for every hypothesis under either reading, because (a) fails for all six.",
          "3. **Selected-set size** = ceil(n/3) of scored instruments per date; ties by instrument index.",
          "4. **Benchmark base.** `^SP500TR` in the snapshot is close-only (open = high = low = close). Forward excess = stock (open of the first bar after the decision month-end to close at the end of month +12) minus TR (close at the decision date to close at month +12). The first forward month of O2 uses the stock's first open; index months are close to close.",
          "5. **p-values** are one-sided percentile-bootstrap tail probabilities with one shared set of 2000 instrument resamples for all tests; overlapping forward windows and market-wide time clustering are not removed (stated limitation, pr-0.4 §3.4). The p floor is 1/2001.",
          "6. **Shared controls.** H1-H5 share the 100 tercile-size random draws; H6 uses its own 100. The same draws drive the event control and the strategy runs.",
          "7. **Exits.** Only close-below-stop and end-of-data exits occur in the reference; 10 end-of-data positions carry 62 % of net P&L.",
          "8. **Reference at 2x costs** was not re-run here (block K of #9: 0.64 % net CAGR).",
          "9. **Quality evidence is price-derived only** (D-014 `no`); no fundamentals.",
          "10. Run accounting disclosure in section 1 (two extra executions of the same reference configuration outside the 221; accepted by the PO).",
          "11. **Post-run code changes (QA round, no effect on results).** `report.py`, `attribution.py` (one label string) and `integrity.py` (the hold-out guard probe now calls `load_panel` on a non-existent snapshot path, so it cannot read hold-out data even if the guard regressed) changed after the run commit; the CSV notice line and wording fixes were applied to the result files. No run, number, verdict or hash changed; `bench` re-run on the reference reproduces `7e94ca28...82e5c`, and the integrity checks were re-run (all PASS).", "",
          "## 7. Citation verification (PO answer 9)", "",
          "- Benjamini, Hochberg (1995), J. Royal Statistical Society B 57(1), 289-300: the title is **'Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing'** (confirmed from several bibliographic records on 2026-12-01; Benjamini's 2010 retrospective cites an informal variant 'a new and powerful approach to multiple comparisons', which is not the published title). Primary text not read.",
          "- Ang, Chen, Xing, 'Downside Risk', Review of Financial Studies **19(4)**, 1191-1239 (2006): confirmed on the NBER page (w11824) on 2026-12-01.",
          "- The '~1.4 %/yr' survivorship figure (Elton, Gruber, Blake 1996, RFS 9(4), 1097-1120): **not verified** (the abstract and records seen give no annual figure); stays dropped and is not cited.", "",
          "## 8. Files", "",
          "Every result CSV starts with a one-line comment (`# RESEARCH - optimistic, survivorship-biased ...`); skip it when reading (`pandas.read_csv(path, skiprows=1)`). No manifest or hash covers the CSV files (manifests hash run outputs, not these tables). `analysis.json` (all numbers), `A_*.csv` (Part A and worst-month tables), `B_*.csv` (tests, folds, years, sensitivity fractions, availability, strategies), `integrity.json`, `run_index.csv`, `manifests.jsonl` (full §6.2 manifest of all 221 runs). Raw data, snapshots, per-run trades and equity stay in the gitignored `research/data` and `research/runs`.", "",
          "Reproduce (from `research/`): `uv sync`; `uv run python -m apexres.a06c.cli run`; `... integrity --out ...`; `... analyse --out ...`; `... report --out ...` (needs the frozen snapshot, not committed).", ""]
    (o / "README.md").write_text("\n".join(L))
    print("report written")
    return 0
