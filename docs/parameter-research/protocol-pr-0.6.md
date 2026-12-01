# Protocol bump `pr-0.6` — A0.6g (sizing and exposure follow-up)

| | |
|---|---|
| **Task** | A0.6g — Sizing and exposure follow-up, cash limits vs buy-and-hold (issue #25). Parent protocols: [`protocol.md`](protocol.md) `pr-0.3`, [`protocol-pr-0.4.md`](protocol-pr-0.4.md) `pr-0.4` and [`protocol-pr-0.5.md`](protocol-pr-0.5.md) `pr-0.5` (content of all three unchanged; this file extends them). |
| **Status** | `APEX-PROPOSAL`, revision 1, approved by PO ([issue #25 comment](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/25#issuecomment-7305083062)). Any PO edit = new revision or version. |
| **Prepared** | 2026-12-01 |
| **Binding input** | PM grooming comment and PO answers 1-7 (issue #25, comment <https://github.com/vadimvvlasov/apex-investment-hub-app/issues/25#issuecomment-7304868551>). |

> **This bump accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision** (`00` §0.1).
> Every value used is already registered in `pr-0.3` §3.8 (`risk_per_leg_pct` 0.5 / 1 / 2, cited there as
> `[SC-033, rule]`, `[SC-035, rule; SC-036, example]`, `[SC-033, SC-037, SC-038, SC-039, rule]`). No new numeric
> threshold, no new value, no leverage. Reporting bins and draw counts below are `APEX-PROPOSAL (no source value)`,
> descriptive or procedural, and decide nothing. Nothing here may be copied into `01`, `06`, a Strategy Profile,
> a screener rule or a fixture. Evidence only. D-010 (add-on sizing) and D-011 (portfolio / day risk caps) stay
> OPEN; M-014 stays SOURCE-CONFIRMED / AMBIGUOUS (mapping DX-04 open).

Conventions as in `protocol.md` §1. Sections cited as `§n` without a file name refer to `protocol.md`
(`pr-0.3`); `pr-0.4 §n` and `pr-0.5 §n` refer to the respective files; sections of this file are `pr-0.6 §n`.

## pr-0.6 §0. Binding PO answers (issue #25)

| # | PO answer | Where applied |
|---|---|---|
| 1 | #25 goes before #16. U0 label on every page plus buy-and-hold and random-subset controls is enough; analyses re-run unchanged on a #16 universe; the 18.09 % buy-and-hold is read as an optimistic upper bound | pr-0.6 §5 |
| 2 | Protocol file `pr-0.6` / `protocol-pr-0.6.md` for #25; #17, if it runs, takes `pr-0.7` | this file (pr-0.5 §0 text, which reserved `pr-0.6` for #17, is not edited) |
| 3 | Exactly two hypotheses, both on `risk_per_leg_pct`, reference = 1 %: **H-G1** 0.5 % vs 1 %, **H-G2** 2 % vs 1 %. Not hypotheses: `max_campaign_risk_pct`, add-on triggers, portfolio and daily caps (descriptive only). Adding any of them needs a new PO decision | pr-0.6 §3, §2 |
| 4 | Run budget derived from the protocol (hypotheses x configs, reuse by hash, repeat runs per pr-0.5), cap fixed before runs and below 800; **100 random-subset draws** as in #23 | pr-0.6 §6, §3.3 |
| 5 | Verdict conditions (f) end-of-data excluded and (g) top-1 / top-5 removed reused from `pr-0.5` §3.3 unchanged; the `concentrated` flag is reported, not a gate | pr-0.6 §3.3 |
| 6 | Results in `docs/parameter-research/results/a0.6g/`; separate protocol file | pr-0.6 §7 |
| 7 | Rename of the duplicate "A0.6f" ID on #18: housekeeping, separate from this task, no scope change | not in this file |

## pr-0.6 §1. Scope and fixed inputs

- Reference configuration: `pr-0.3` §3.12 on snapshot `snap-20261201-aaa4b532` (sha256 `aaa4b5325aca94cd29095c6f344400b1575ac9e85eeb6a824b2aa04efa4fafa7`, no re-fetch). Development period 2000-01..2017-12 only. Cost model `cm-0.1`. The reference carries `risk_per_leg_pct` 1, `max_campaign_risk_pct` 2, `max_portfolio_open_risk_pct` 10, daily new risk 4, add-on trigger `none`.
- **First step of the run phase:** reproduce the reference output hash `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c`. A mismatch stops the task.
- **Tie-out to #23** (differences explained): 586 filled trades, 1,528 entry candidates, 939 skipped for cash (933 of them at 75-100 % of capital invested), 3 skipped by risk caps, relaxed-cash run 9.02 % net CAGR with max drawdown -55.6 % (hash `5413e8f3...77265`), reference net CAGR 2.00 %, max drawdown -36.14 %, top-5 instruments 84.5 % of net P&L; equal-weight buy-and-hold of U0 18.09 % CAGR, max drawdown -53.56 % (#9, `results/README.md`).
- Fact the design relies on (as pr-0.5 §1, from `research/src/apexres/runner.py`; to be re-verified before any run): candidate trades are produced independently of portfolio state, and `risk_per_leg_pct` changes only the position size of each candidate (stop distance is unchanged). Therefore the **candidate pool (1,528) is the same in all three arms**; the arms differ only in how many candidates the portfolio replay can fund and in how the portfolio / daily risk caps bind. With the caps held at the reference (10 % open risk, 4 % new risk per day), a 2 % leg caps open positions at 5 and new entries at 2 per day, a 0.5 % leg at 20 and 8; the caps are therefore expected to bind far more often in H-G2 than in the reference (3 skips). They are **held at the reference values, not varied** (PO answer 3), and their skips are reported per arm (table D5).
- Validity: leg 0.5 and leg 2 with `max_campaign_risk_pct` 2 are valid combinations of `pr-0.3` §3.8 (a leg risk above the campaign cap is invalid and never run).
- Out of scope (issue #25): any default, threshold or rule change, D-010 / D-011 decisions, strategy defaults (#18); survivorship-free universe (#16); production re-run (#15); `STRUCTURE_SUPPORT`, retest, risk tier by trend stage, Phase 2 boundary tests (#17); fundamentals (#21); new exit models and entry orderings (done in #23, not supported); leverage / margin, sector and per-name caps; the 2018+ hold-out.

## pr-0.6 §2. Descriptive tables (no hypothesis; not in the multiple-testing count)

All tables are computed from stored trade logs or labelled runs, carry trade counts, and any cell with < 30 trades
shows `insufficient sample` (§4.4), never zero. Bins below are `APEX-PROPOSAL (no source value)`, fixed before any
run, descriptive only. Every table and CSV carries the U0 label (pr-0.6 §5) and shows equal-weight buy-and-hold of
U0 with its own max drawdown next to every strategy figure.

| Table | Definition |
|---|---|
| D1 Exposure over time | for the reference, the H-G1 arm, the H-G2 arm and the #23 relaxed-cash run: month-end share of capital invested and number of open positions, mean and by year; idle capital (1 minus share invested), time-weighted mean; share of months with > 75 % invested |
| D2 Drawdown vs capital deployed | per arm: max drawdown, share of capital invested and number of open positions at the drawdown trough, time-weighted mean exposure, net CAGR per unit of mean exposure (descriptive ratio, not an objective); the same for buy-and-hold of U0 |
| D3 Decomposition of the gap | steps reference (2.00 %) -> relaxed-cash (9.02 %, #23 S5, reused by hash) -> equal-weight buy-and-hold of U0 (18.09 %), with CAGR and max drawdown at each step. Step 1 = cash limits, step 2 = the strategy's own entries and exits **plus** universe composition. Where the snapshot allows it, a third context row (S&P 500 TR buy-and-hold over the same period, the benchmark already used for C1 in `pr-0.4` §3.1) separates how much of the buy-and-hold figure belongs to U0 itself; if not computable it is reported `unknown`. **The steps are descriptive and not additive causal shares**: the relaxed-cash run also changes drawdown and the order in which capital is used |
| D4 Buy-and-hold of U0 | equal-weight buy-and-hold with CAGR, max drawdown, by year; the 18.09 % is read as an optimistic upper bound (U0) |
| D5 Skips and cap binding per arm | for the reference and both arms: fills, skipped for cash (by share-of-capital bin 0-25, 25-50, 50-75, 75-100 %), skipped by portfolio risk cap, skipped by daily risk cap, number of days on which a cap was binding. Portfolio and daily caps are **descriptive only** here (PO answer 3) |
| D6 Concentration per arm | top-1 and top-5 instrument share of net P&L, `concentrated` flag (top-5 > 50 %), end-of-data positions: count and share of net P&L; reported, not a gate |
| D7 #9 block R, read-only | the 90 stored block R outputs (reused by hash, not re-executed) side by side, with `risk_per_leg_pct` as the column of interest, the number of configurations evaluated stated (90 in block R, 755 in #9) and a note that these values were seen before this protocol (pr-0.6 §3.4) |
| D8 Random-subset control summary | per arm: distribution (mean, p5, p50, p95) of net CAGR, max drawdown, CAGR / abs(max DD), fills and share invested over the 100 draws (pr-0.6 §3.2) |

## pr-0.6 §3. Pre-registered hypotheses (written before any run)

Total: **H-G1, H-G2 = 2 hypotheses**, each with 2 pre-registered outcomes = **4 primary tests**.
Long-only context (D-013 `no`). Comparator for both = the reference (`risk_per_leg_pct` 1 %, all other settings of
`pr-0.3` §3.12 unchanged, including `max_campaign_risk_pct` 2, portfolio cap 10 %, daily new risk 4 %, add-on `none`).

### 3.1 The two hypotheses

| ID | Arm (only `risk_per_leg_pct` changes) | Source tag | Rationale (PO, not a source value) | Direction |
|---|---|---|---|---|
| H-G1 | `risk_per_leg_pct` = 0.5 | `[SC-033, rule]` | #23 skipped 939 of 1,528 entries for cash; smaller legs fit more positions and diversify (top-5 carry 84.5 % of net P&L) | O1 and O2 higher than the reference |
| H-G2 | `risk_per_leg_pct` = 2 | `[SC-033, SC-037, SC-038, SC-039, rule]` | opposite direction: tests whether concentration helps or hurts | O1 and O2 higher than the reference |

For H-G2 the pre-registered direction is the same "higher than the reference" as for H-G1 (one-sided in both).
A result in the opposite direction is **reported with equal prominence as "not supported (opposite direction)"** and is
not part of the family: no second one-sided test and no two-sided test is added. Both arms change exposure, so
**both are labelled "upper bound, not a rule"** wherever they raise or change capital deployed; no leverage claim
(the per-position risk stays within `pr-0.3` §3.8 and the portfolio caps stay at the reference).

Outcomes (statistic computed for the arm and for the reference, both on the same candidate pool; portfolio level):

- **O1** net CAGR / |net max drawdown| (the `pr-0.3` §5.2 primary objective for portfolio runs), development period, end-of-data positions marked to the last close.
- **O2** net CAGR (reported with the max drawdown alongside), same basis.

### 3.2 Random-subset control (PO answer 4: 100 draws)

Purpose: separate "a different size fits a different set of trades" from "any subset of the same number of candidates
of the same universe would do as well". Construction per arm (`APEX-PROPOSAL (no source value)`, fixed here):

1. Pool = the 1,528 candidate trades of the arm (sized at the arm's `risk_per_leg_pct`, stops and exits unchanged).
2. Draw d (d = 1..100, seed recorded in the manifest, derived from the base seed 20261201 and d): a seeded random subset of **n_arm** candidates drawn uniformly without replacement, where n_arm = the number of fills of that arm's real run. Same number of positions, random instruments and random dates.
3. The subset is replayed through the unchanged portfolio replay (same sizing, same caps, same cash constraint, same-bar ties by the reference priority). The realised fills of a draw may be below n_arm when cash or caps skip some of them; fills and share invested are reported (table D8).
4. 100 draws per arm = 200 runs; a draw is a control, not a trial (not in `N_trials`, not repeated; seeds recorded).

The reference is not given its own subset control: it is the comparator, and the tested difference is arm minus reference.

### 3.3 Statistical test and verdict rule (both hypotheses)

- **p-values.** Both outcomes of both hypotheses are portfolio-level statistics with no per-trade sampling (the same situation as O2 of H-F5..H-F7, `pr-0.5` §3.3). One-sided p = (1 + number of the arm's 100 random-subset draws with a value >= the arm's value) / 101 (resolution 1/101, `pr-0.4` §5 control 2 design). A p-value therefore answers "does this arm beat random selection of the same number of candidates"; the comparison with the reference is carried by condition (a) direction and by (c)-(g).
- **Minimum sample.** An arm with < 30 trades gives `insufficient sample` for that test, with no p-value; the test stays in the family count.
- **Family and correction (reused from `pr-0.4` §3.4 / `pr-0.5` §3.3).** The family is the **4** primary tests. **Benjamini-Hochberg FDR at q = 0.10** is primary; **Benjamini-Yekutieli** and **Bonferroni (4 tests)** are sensitivity columns; the verdict reads the adjusted p of O1, O2's adjusted p is reported alongside. With 100 draws the smallest attainable p is 1/101 and the smallest Bonferroni-adjusted p is 4/101 = 0.040, so (a) is reachable. A test that is `insufficient sample` is excluded from the procedures and the number excluded is stated.
- **Labels (reused).** "Evidence consistent with H" only if all of (a)-(g) hold. A pass of (a) under BH only (BY or Bonferroni fails), with (b)-(g) holding, is **"weak evidence"** (never "evidence consistent with H"). Otherwise "not supported" or `insufficient sample`. No result is called proof of an edge or a recommendation; failed hypotheses get equal prominence.
  - (a) O1 of the arm is higher than the reference's O1, its BH-adjusted p <= **0.10**, and it also passes BY and Bonferroni.
  - (b) O2 of the arm is higher than the reference's O2; its own adjusted p is reported (supporting condition).
  - (c) Same sign of the O1 difference (arm minus reference) in at least **4 of 5** Daily validation windows (2008-09, 2010-11, 2012-13, 2014-15, 2016-17, `pr-0.3` §4.3 and §5.3 c), each statistic computed on the equity curve of the run restricted to the window. A window with < 30 trades in either arm is `insufficient sample`; fewer than 4 evaluable windows means (c) fails.
  - (d) Same sign of the O1 difference at **2x costs** (`cm-0.1` sensitivity); otherwise flag `cost-sensitive` and (d) fails.
  - (e) **Control.** O1 of the arm exceeds the 95th percentile of its 100 random-subset draws; if not, the label is **"no evidence beyond the universe's own bias"**. Equal-weight buy-and-hold of U0 is shown next to the verdict. A strategy figure below buy-and-hold (18.09 % CAGR, max drawdown -53.56 %) carries the label "below buy-and-hold of U0" as context; it is **not** an additional gate (making it one would make "evidence consistent with H" unreachable by construction; PO may change this, pr-0.6 §8).
  - (f) **End-of-data robustness (pr-0.5 §3.3 (f), unchanged).** Same sign of the O1 difference computed with end-of-data positions excluded in both arms. Applied to the portfolio statistic by rebuilding the equity curve from the stored trade logs without re-simulating cash (no extra runs).
  - (g) **Concentration robustness (pr-0.5 §3.3 (g), unchanged).** Same sign of the O1 difference with the top 1 and the top 5 instruments (by net P&L in the reference arm) removed from both arms (`pr-0.3` §5.4), by the same log-based rebuild. The `concentrated` flag (top-5 share > 50 %) is reported for every arm next to the verdict and is not a gate.
- **Strategy-level metrics** (reported, not optimised): the `pr-0.3` §5.2 set, net and gross (gross from logged per-trade fields; the portfolio-level zero-cost figure is the #9 `ref/cost0.0x` run, hash `656a56b9...`, reused), by year and regime. Deflated Sharpe (L1) is reported with `N_trials` = **3** (the reference and the two arms; the 200 subset draws are controls, not trials; dispersion estimated from those 3 runs only), and the report also states that #9 evaluated 755 configurations before.

### 3.4 Forking-path disclosure (extends `pr-0.4` §3.4 and `pr-0.5` §3.4; wording for PO review)

Proposed text, carried unchanged into every report page:

> "The reference configuration and this analysis follow from earlier results that were already known. The #9
> block R results (90 configurations; best by CAGR / max drawdown was `leg0.5/camp2.0/port10.0/day4.0/target`,
> a configuration with 0.5 % legs and an add-on trigger) were seen before the hypotheses H-G1 and H-G2 were
> written; the `risk_per_leg_pct` values 0.5 and 2 were already evaluated in block R, so H-G1 in particular is not
> independent of a result already seen. The #23 results were also seen: 939 of 1,528 candidates skipped for lack
> of cash, 933 of them at 75-100 % of capital invested, relaxed-cash 9.02 % net CAGR with max drawdown -55.6 %,
> 3 skips by risk caps, 7 of 7 hypotheses not supported, equal-weight buy-and-hold of U0 18.09 %. The two
> hypotheses, their direction, the controls and the verdict rule were fixed before any run of this analysis and
> were not tuned on any result of it. The number of tests is disclosed: 2 hypotheses, 4 primary tests, and the
> strategy runs listed in pr-0.6 §6. The universe consists of current index constituents, so the results are
> survivor-biased and optimistic; they are an upper bound, not an estimate of live performance."

The PO may edit this text; an edit means a new revision. Every result states: hypotheses = 2, primary tests = 4,
strategy runs = as in pr-0.6 §6, total.

## pr-0.6 §4. Integrity additions (extends `pr-0.3` §6.1-6.2, `pr-0.4` §4 and `pr-0.5` §4)

| Check | Rule |
|---|---|
| Reference first | reference hash `7e94ca28...82e5c` reproduced before any other run; mismatch stops the task |
| Reused runs | each reused run (pr-0.6 §6) is re-executed once at the A0.6g commit and its output hash must equal the recorded hash; any mismatch stops the task |
| Same candidate pool | a check that the candidate list (count 1,528, ids) is identical across the three arms; a difference stops the task |
| Subset draws | a unit test asserts that every subset has exactly n_arm distinct candidates drawn from the arm's pool, that equal seeds give equal subsets, and that no draw reads data after the signal bar of its candidates |
| Valid combinations | a test asserts that no run uses a `risk_per_leg_pct` above `max_campaign_risk_pct` or a value outside `pr-0.3` §3.8; no leverage (a test asserts that invested capital never exceeds equity) |
| Awkward cases (tested) | cap binding (skips counted by reason), draws with fewer fills than n_arm (reported), an arm or window with < 30 trades (`insufficient sample`), unknown value (reported `unknown`, no mock fallback), censored end-of-data positions (flagged) |
| No same-close fill, one adjustment mode, completed bars only | as `pr-0.4` §4; split + dividend for every run (D-006 held at reference) |
| Hold-out guard | a test asserts no bar dated >= 2018-01-01 is read for any #25 computation; any open is reported "burned" |
| Reproducibility | every new non-control strategy run is repeated once and the hashes compared (budget rows marked "repeat"); subset draws record their seeds |
| Manifest | §6.2 fields plus `protocol_version = pr-0.6`, `po_approval_ref` (issue #25 approval comment URL), hypothesis id, seeds, label `RESEARCH — optimistic, survivorship-biased; not product data` (exposure-raising and relaxed-cash runs add `UPPER-BOUND-NOT-A-RULE`), `dirty` = false |
| Scope | sandbox under `research/**` only; no import from or to `domain/` or production code (D-017 c); no value copied into `01`, `06`, a profile or a fixture; `pr-0.3`, `pr-0.4`, `pr-0.5` values unchanged |

## pr-0.6 §5. Survivorship and look-ahead handling

- Every table, CSV and page carries: "optimistic, survivorship-biased; U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date" (D-017 caveats a-d).
- **Direction of the bias for these questions.** Candidates, skipped candidates and instruments all come from today's index members, i.e. from survivors and past winners (L8-L11). Sizing and exposure gains, and the buy-and-hold figure of 18.09 %, are therefore **likely too favourable**. The sources checked in `pr-0.4` §1 give no transferable magnitude; **no magnitude is inferred and no correction is applied.**
- **Controls in every verdict:** equal-weight buy-and-hold of U0 (context next to every strategy figure, with its own max drawdown); the 100-draw random-subset control per arm (pr-0.6 §3.2); the unchanged reference as comparator. A result that does not beat its control is "no evidence beyond the universe's own bias". The relaxed-cash run and any run that raises exposure are **upper bound, not a rule**; no leverage claim.
- **Reading with #16:** every table and hypothesis is defined so that it can be re-run unchanged on a survivorship-free universe (same candidate pool logic, same arms, same controls, same rule); a result that disappears there is attributed to survivorship and membership look-ahead. #16 is not a blocker (PO answer 1), and no result is a recommendation or adopts a sizing, exposure or cap rule (a separate PO decision under D-010 / D-011, #18).
- **Hold-out 2018+ is closed:** not opened, not loaded; opening it needs a PO-frozen shortlist (`pr-0.3` §4.2), which does not exist.

## pr-0.6 §6. Run budget (PO answer 4; reference ceiling 800)

Derived from the hypothesis list; a run = one configuration x one data mode x one cost multiplier, as `pr-0.3` §3.11.
**Reused = identical output hash**: the run exists in #9 / #23 with a recorded hash (`results/run_index.csv`,
`results/a0.6f/run_index.csv`); it is not a new configuration, but it is re-executed once at the A0.6g commit and must
reproduce that hash (pr-0.6 §4), so it counts against the cap as a verification run (conservative, as pr-0.5 §6).

| Block | Runs | New / reused | Derivation |
|---|---|---|---|
| R-ref | 1 | reused (#9 run 705 `leg1.0/camp2.0/port10.0/day4.0/none`, same as run 616 `m1/atr7x4`, hash `7e94ca28...`) | reference hash check |
| R-ref-2x | 1 | reused (#9 run 754 `ref/cost2.0x`, hash `9e1e655f...`) | comparator for condition (d) |
| G-1x | 2 | reused (#9 run 669 `leg0.5/camp2.0/port10.0/day4.0/none` `06441a90...`; run 723 `leg2.0/camp2.0/port10.0/day4.0/none` `b87e9471...`) | H-G1, H-G2 at `cm-0.1`; the other 88 block R runs are read from stored outputs for table D7 (not re-executed, no budget) |
| G-2x | 2 | new | H-G1, H-G2 at 2x costs, condition (d) |
| G-repeat | 2 | new | one repeat per new run (hash equality) |
| D-relaxed | 1 | reused (#23 relaxed-cash run, hash `5413e8f3...77265`) | table D3, upper bound |
| C-subset | 200 | new | 100 random-subset draws x 2 arms (pr-0.6 §3.2) |
| **Total** | **209** | 5 reused (verification), 204 new | |

**Cap = 209 runs** (below the 800 reference ceiling), fixed before runs. No contingency: any extra run, hypothesis,
value, cap variant, window or cost level needs a version bump and a new PO approval; the cap is never raised.
Descriptive tables D1, D2, D4-D7, the log-based conditions (f), (g) and the correction procedures are computed from
stored trade logs and are not strategy runs. The gross column of each arm is derived from logged per-trade fields
(no extra runs). Run time per run in #9 was about 0.15 s, so compute cost is not a constraint; the cap is a
methodological limit.

## pr-0.6 §7. Deliverables

After PO approval by name (comment URL linked in the issue and written in every manifest), the run phase follows
in this order: reference hash, #23 tie-out, descriptive tables D1-D7, H-G1 and H-G2 at 1x and 2x, random-subset
draws and D8, verdicts.

- `docs/parameter-research/protocol-pr-0.6.md` (this file) and a change-log row in `protocol.md` §9; no edit of `pr-0.3` / `pr-0.4` / `pr-0.5`.
- Sandbox code and tests under `research/**` (`uv run pytest`, `uv run ruff check` pass): the subset-draw control and the arm configurations are new code, written only after approval.
- Report, tables, manifests and integrity under `docs/parameter-research/results/a0.6g/`; existing results unchanged. Raw data, snapshots and per-run trades stay in gitignored `research/data` and `research/runs`.
- An A0.6g entry in `docs/05-IMPLEMENTATION-BACKLOG.md` (added with the results, not with this protocol). `01` and `06` unchanged.

## pr-0.6 §8. Points for PO attention when approving

1. **Statistic and p-value design.** The hypotheses are about portfolio outcomes, so O1 / O2 are portfolio statistics (net CAGR / |max DD|, net CAGR) and the p-value comes from the 100 random-subset draws, not from a per-trade bootstrap. The comparison with the reference is by direction (a), (b) and robustness (c)-(g). The PO may require a different test (a new revision).
2. **Control construction.** Random subsets are replayed through the portfolio (200 runs, 100 draws per arm) and are sized to the arm's own fill count. The alternative, a trade-level control with no portfolio replay, is cheaper (cap 9 runs) but gives no portfolio-level distribution for O1 / O2.
3. **Buy-and-hold is context, not a gate.** The reference (2.00 %) is far below 18.09 %; a gate on beating buy-and-hold would make a positive verdict unreachable by construction. Every verdict still carries the "below buy-and-hold of U0" label.
4. **(f) and (g) on portfolio statistics** are computed from stored trade logs without re-simulating cash (no extra runs), a stated approximation of "removed from both arms" in `pr-0.5` §3.3.
5. **Caps held at the reference.** With a 2 % leg the portfolio cap (10 %) and daily cap (4 %) allow only 5 open positions and 2 new per day, so H-G2 may be dominated by cap binding and not by size. Caps stay constant (PO answer 3) and their skips are reported (D5); varying them needs a new PO decision.
6. **H-G1 is not independent of #9 block R** (0.5 % legs ranked best there); disclosed in pr-0.6 §3.4.
7. **#17 and `pr-0.5` §0**: `pr-0.6` is used by #25 as the PO decided; the older sentence in `pr-0.5` §0 stays unedited and is superseded by pr-0.6 §0 item 2.
8. D-014 is OPEN in `06` while `pr-0.3` treats it as `no`; kept as written (no fundamentals used).

## pr-0.6 §9. Change log (this file)

| Version | Date | Change |
|---|---|---|
| `pr-0.6` | 2026-12-01 | New (A0.6g, issue #25): descriptive tables D1-D8; hypotheses H-G1 (`risk_per_leg_pct` 0.5 vs 1) and H-G2 (2 vs 1), 4 primary tests, BH / BY / Bonferroni plan reused from `pr-0.4` §3.4 / `pr-0.5` §3.3, 100-draw random-subset control per arm, verdict rule with (f) and (g) reused, forking-path text, integrity additions, survivorship text, run budget cap 209. `pr-0.3`, `pr-0.4`, `pr-0.5` unchanged. No threshold accepted, no M-xxx upgraded, no D-xxx closed. Draft, not approved. |
| `pr-0.6` | 2026-12-01 | Status header changed to approved by PO (issue #25 comment 7305083062); no other change. |
