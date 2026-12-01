# Protocol bump `pr-0.4` — A0.6c (loss attribution and price-derived stock quality)

| | |
|---|---|
| **Task** | A0.6c — Loss attribution and stock-quality evidence (issue #20). Parent protocol: [`protocol.md`](protocol.md) `pr-0.3` (content unchanged; this file extends it). |
| **Status** | `APEX-PROPOSAL / draft for PO`. Protocol version `pr-0.4` (draft, revision 2: PO answers to §8 and QA notes applied; not yet approved). **Gate 2: no run, no experiment code execution on real data and no hold-out access until the PO approves `pr-0.4` by name in an issue #20 comment.** Any PO edit = new version (`pr-0.5`, ...). |
| **Prepared** | 2026-12-01 |
| **Binding input** | PO decisions on grooming questions (issue #20, comment 7302103362), items 1-8; PO answers to the §8 open questions (issue #20, comment 7302402148), items 1-9, applied in revision 2; QA verdict on PR #22 (comment 7302423607). |

> **This bump accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision** (`00` §0.1).
> Every number is `APEX-PROPOSAL (no source value)` unless a source label is shown. Where a literature source
> motivates a *method*, it does not supply a *value*: no source below gives a value for this strategy.
> Nothing here may be copied into `01`, `06`, a Strategy Profile, a screener rule or a fixture.
> Quality means **price-derived behaviour only** (D-014 `no`; no fundamentals in the snapshot).

Conventions as in `protocol.md` §1 (labels, legend). Sections cited as `§n` without a file name refer to
`protocol.md`; sections of this file are written `pr-0.4 §n`.

## pr-0.4 §0. Binding PO decisions (issue #20, comment 7302103362)

| # | Decision | Where applied |
|---|---|---|
| 1 | One issue; attribution first, then stock quality; the `pr-0.4` gate stays inside | pr-0.4 §2, §3 |
| 2 | Quality = price-derived only; Engineer proposes characteristics and "market decline" / "outperform" definitions as `APEX-PROPOSAL`; PO approves | pr-0.4 §3.1-3.3 |
| 3 | Run budget proposed here from hypothesis count and multiple-testing correction (§5.4); reference ceiling 800 runs | pr-0.4 §6 |
| 4 | Survivorship-biased analysis explicitly labelled as an upper bound, plus control group (random subsets of the same size); re-check on the #16 universe when available | pr-0.4 §5 |
| 5 | Results in `docs/parameter-research/results/a0.6c/`; `pr-0.4` as a separate versioned file next to `protocol.md`, referenced from it | this file; `protocol.md` §9 |
| 6 | #15 is renamed (A0.6d); #20 keeps A0.6c | - |
| 7 | Best-practice research is a sub-task of preparing `pr-0.4`; output = sources for `APEX-PROPOSAL`, not ready thresholds | pr-0.4 §1 |
| 8 | Fundamental screening out of scope (needs point-in-time data and open D-014); separate follow-up issue after attribution | out of scope |

Note: the issue body (acceptance criterion 1, constraints) said `pr-0.4` lives inside `protocol.md`; decision 5
supersedes that wording and the issue body was updated to match. `protocol.md` receives only a change-log row and a pointer here.

## pr-0.4 §1. Best-practice research (sub-task, decision 7)

Method: web search plus fetch of abstracts / preprints on 2026-12-01. **Verification level is stated per
source.** Full texts of journal papers were not read; only what is marked "abstract seen" or "abstract fetched" was
checked, and only for the claims named in that row. Claims marked "unverified" were not checked at all. Nothing is marked `SOURCE-CONFIRMED`: these are literature motivations, not methodology rules.
Primary finance literature is mostly on SSRN / NBER / journals, not arXiv; arXiv items found are labelled.

### 1.1 Sources

| ID | Source | Verification | What it supports |
|---|---|---|---|
| L1 | Bailey, López de Prado, "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", J. Portfolio Management 40(5), 94-107 (2014); SSRN 2460551 (<https://papers.ssrn.com/abstract=2460551>) | abstract seen (search result) | Sharpe adjusted for number of trials, skewness, kurtosis; expected maximum Sharpe of N trials scales with cross-trial Sharpe dispersion |
| L2 | Bailey, Borwein, López de Prado, Zhu, "Pseudo-Mathematics and Financial Charlatanism", Notices of the AMS (May 2014) (<https://scholarworks.wmich.edu/math_pubs/40/>) | abstract seen | A backtest that does not report the number of configurations tried cannot be assessed for overfitting |
| L3 | Harvey, Liu, Zhu, "... and the Cross-Section of Expected Returns", Rev. Financial Studies 29(1), 5-68 (2016); NBER w20592 (<https://www.nber.org/papers/w20592>) | abstract seen | Multiple-testing framework; new factors should clear t about 3.0, not 2.0 (value is for the factor-zoo setting, not for this study) |
| L4 | Benjamini, Hochberg, "Controlling the false discovery rate", J. Royal Statistical Society B 57, 289-300 (1995) | citation confirmed via secondary hits; the exact title wording differs between secondary sources, check before citing in a report (PO answer 9: verify the title from the primary text before any report cites it, run phase) | FDR control for independent tests |
| L5 | Benjamini, Yekutieli, "The control of the false discovery rate in multiple testing under dependency", Ann. Statistics 29(4), 1165-1188 (2001) (<https://projecteuclid.org/euclid.aos/1013699998>) | abstract seen | BH valid under positive regression dependency; conservative variant (BY) under arbitrary dependence |
| L6 | Ang, Chen, Xing, "Downside Risk", NBER w11824 (<https://www.nber.org/papers/w11824.pdf>), Rev. Financial Studies 2006 | abstract seen via search; NBER page checked by QA: Rev. Financial Studies 2006, 19(4), 1191-1239 (volume confirmed by QA; re-verify from the primary text before a report cites it) | Downside risk (covariance with market in market declines) is priced in the cross-section beyond ordinary beta; motivates downside beta (C3). **Sign caveat:** Ang et al. report that stocks with high downside beta earn higher average returns (a premium of roughly 6 % per year per QA's reading of the abstract; value not verified here). H2 and H3 hypothesise the opposite direction (low downside capture / beta is better); they are directionally contrary to L6, and L7 adds a low-volatility confound. L6 motivates the *measure*, not the *sign* of H2/H3 |
| L7 | CAIA, "Back to Portfolio for the Future" (<https://caia.org/node/7111>) | search snippet only | Caution: downside beta / capture are said to suit asset classes and funds better than single stocks; downside stocks load on the low-volatility factor (confound for C5) |
| L8 | Daniel, Sornette, Wohrmann, "Look-Ahead Benchmark Bias in Portfolio Performance Evaluation", **arXiv:0810.1922** (<https://arxiv.org/abs/0810.1922>) | abstract fetched (arXiv abstract page); the body text was not read | Using end-of-period index constituents instead of constituents at the start overstates returns, "up to about 8 % per year" for the S&P 500 (as stated in the abstract); the abstract also supports testing against random portfolios built under similar constraints. A specific numerical example (6.4 %/y vs 2.3 %/y, 2001-2006) appeared in an earlier draft of this file but is **not in the abstract and is unverified; dropped** |
| L9 | Elton, Gruber, Blake, "Survivorship Bias and Mutual Fund Performance", Rev. Financial Studies 9(4), 1097-1120 (1996) | citation confirmed; any magnitude ("about 1.4 % a year" was seen only in a secondary source) is **unverified and dropped** (PO answer 9; may be restored only after verification from the primary text) | Survivorship overstates measured performance (direction only); evidence is for mutual funds, not stocks |
| L10 | Carhart, Carpenter, Lynch, Musto, "Mutual Fund Survivorship" (<https://pages.stern.nyu.edu/~jcarpen0/pdfs/CarhartCarpenterLynchMusto.pdf>) | search snippet only | Survivorship bias in average performance typically grows with sample length when survival depends on multi-period performance |
| L11 | Ranse, "Survivorship Bias in Emerging Market Small-Cap Indices: Evidence from India's NIFTY Smallcap 250", **arXiv:2603.19380** (preprint, not peer reviewed) (<https://arxiv.org/abs/2603.19380>) | abstract fetched | Current-constituent vs all-historical-member portfolios: reported +4.94 percentage points of annual return (Indian small caps, 2016-2025); direction and order of magnitude only, not transferable to U0 |

Not consulted (stated so as not to imply coverage): White's reality check / Hansen SPA, probability of backtest
overfitting (CSCV) papers, a primary source for the Morningstar-style capture-ratio convention.

### 1.2 Findings by topic and how they enter pr-0.4

**Price-based quality / downside capture (L6, L7).** The literature supports measuring relative strength, downside
beta, drawdown and volatility from prices alone, but gives **no cut-off** for any of them and warns the
downside measures are noisy and overlap with low volatility. Consequence: selection uses **cross-sectional
rank (terciles) with no absolute threshold** (pr-0.4 §3.2), plain volatility is included as a competing
explanation (H5), and a minimum number of index-down observations is required (pr-0.4 §3.2).

**Look-ahead avoidance (L8, protocol §6.1).** Two distinct look-aheads: (a) data used at a decision date that
was not known then (handled by the existing `bar_end <= t` rule and truncation re-run check, extended to every new
feature, pr-0.4 §4); (b) **universe look-ahead**: U0 = today's constituents selects past winners (L8). (b)
cannot be removed with this data. It is labelled and bounded by controls (pr-0.4 §5), not corrected.

**Multiple testing (L1-L5).** The count of hypotheses and configurations must be disclosed (L2, already in
§5.4); correct the family of primary tests by FDR control (L4, L5); report a deflated Sharpe for the strategy-level
results with the trial count (L1). L3 is context for how large a t-statistic is plausible after data mining; its
3.0 is **not** adopted as a cut-off here.

**Survivorship (L8-L11).** Direction is unambiguous (upward bias on absolute and on "winner" measures); magnitude
is data- and market-specific (the only magnitudes checked against an abstract are up to about 8 %/y for index-membership
look-ahead for the S&P 500 (L8) and about 5 percentage points for Indian small caps (L11); fund-level magnitudes
(L9) are unverified and not quoted) and none is transferable. Consequence: no correction is applied; results are an upper
bound (decision 4) and are compared with a same-size random control and equal-weight U0.

## pr-0.4 §2. Part A — loss attribution (descriptive, no hypotheses)

Applies to the #9 reference configuration (§3.12) on snapshot `snap-20261201-aaa4b532`, development period only
(2000-2017). **No hypothesis is tested in Part A; it does not enter the multiple-testing count.** Reported
tables, each with trade counts and `insufficient sample` (< 30, §4.4) instead of zero or pass:

| Table | Definition (`APEX-PROPOSAL`) |
|---|---|
| A1 Signal funnel | counts and P&L by stage: eligible -> Phase 1-3 checklist -> entry trigger -> filled -> stop-out / other exit; exit type = stop, other (as implemented in the reference run) |
| A2 Gross vs net | net vs gross CAGR and P&L; cost split into commission / half-spread / entry slippage / stop slippage **computed from logged per-trade cost fields** (no extra runs); portfolio-level gross from one zero-cost run (pr-0.4 §6) |
| A3 By year, by regime | calendar year; regime = S&P 500 vs Weekly SMA200 (SC-063 proxy, §5.4), diagnostic only |
| A4 Concentration | top-1, top-5 instruments, top 10 % of trades; `concentrated` flag per §5.4 (> 50 % top-5 share) |
| A5 MFE vs realised | MFE (R and %) vs realised; share of MFE given back (descriptive ratio, no threshold) |
| A6 Exposure | % time and % capital invested, concurrent positions |
| A7 Tie-out | 586 trades, net CAGR 2.00 %, gross 3.41 %, top-5 share 84.5 % (#9 report); differences explained |

First step of the run phase: reproduce output hash `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c`
(snapshot sha256 re-verified, no re-fetch). A mismatch stops the task.

## pr-0.4 §2a. Descriptive table: worst index months (PO answer 4)

Not a hypothesis, not one of the 12 primary tests, not in the multiple-testing count and not used for selection.
Reported next to Part A: the worst 10 % and the worst 20 % of S&P 500 TR monthly returns in the development period
(2000-2017; both cut-offs reported, no choice between them is made), listing for each month: date, index return,
equal-weight U0 return, median stock return, share of scored instruments with a negative return, and the return of the
reference strategy and of each selected tercile (Part B) in that month. Counts below 30 are shown as
`insufficient sample` (§4.4). **Clarification (PO approval condition):** the worst-10 % table covers about 22 months
(10 % of about 216 development months), which is below the 30 limit of §4.4, so it **always carries the
`insufficient sample` flag**; it is a descriptive table with a small-n warning, not a suppressed one, and the flag is
shown next to every aggregate in it. The worst-20 % table (about 43 months) is evaluated against the limit normally.
No new threshold is introduced. These months overlap with the index-down months of pr-0.4 §3.1 but do not replace
them.

## pr-0.4 §3. Part B — price-derived stock quality (pre-registered hypotheses)

### 3.1 Definitions

All quantities are computed at each **decision date** `t` = last completed month-end bar of the instrument
calendar, **from bars with `bar_end <= t` only**, on the reference adjustment mode (split + dividend, §3.10).
Benchmark = S&P 500 total return `^SP500TR` (§4.1). Instruments in U0 that pass the point-in-time eligibility
of §4.1 at `t` form the cross-section; others are not scored at `t`. **Instrument availability is reported per decision
date** `t` (PO answer 1): number of U0 instruments with data, number eligible, number scored, number `unknown`
(with reason), so that the survivor-shaped cross-section in early years is visible.

| Term | Definition | Label |
|---|---|---|
| Measurement window `W` | trailing 36 monthly returns (month-end to month-end, adjusted close) | `APEX-PROPOSAL (no source value)` |
| Index-down month | calendar month whose S&P 500 TR return is **< 0** (threshold zero, no tuned value) | `APEX-PROPOSAL (no source value)` |
| Minimum down months | a stock is scored only if `W` contains >= 12 index-down months and >= 36 valid stock returns; else `unknown`, excluded, counted, never passed | `APEX-PROPOSAL (no source value)` |
| "Market decline" (primary) | the index-down months above, used for both characteristic (C2, C3) and realised outcome (O2) | `APEX-PROPOSAL` |
| "Market decline" (diagnostic) | bear regime = S&P 500 vs Weekly SMA200 (SC-063 proxy, §5.4); reported in A3 / by-regime tables only, not used to select | `APEX-PROPOSAL` |
| "Outperform" | stock total return over the forward window exceeds the S&P 500 TR return over the same window; reported as median excess return and as hit rate | `APEX-PROPOSAL` |
| Forward window | 12 months from the first bar after `t` (consistent with §5.1 "from the next tradable price", no same-close fill); decision dates limited so the window ends <= 2017-12 | `APEX-PROPOSAL (no source value)`; 12 months matches the protocol's Monthly-block horizon |

### 3.2 Candidate characteristics and selection rule

| ID | Characteristic (higher score = more "quality") | Motivation |
|---|---|---|
| C1 | relative strength: stock minus S&P 500 TR compounded return over `W` | price-only relative performance |
| C2 | negative downside capture: `-( mean stock return / mean index return )` over index-down months in `W` (lower capture = better) | drawdown behaviour in declines (L6, L7) |
| C3 | negative downside beta: `-( cov(r_s, r_m \| r_m<0) / var(r_m \| r_m<0) )` over `W` | L6 |
| C4 | negative maximum drawdown depth of the stock's monthly close series over `W` | decline behaviour, no index needed |
| C5 | negative realised volatility of monthly returns over `W` | competing explanation (low volatility; L7) |

**Selection rule (`APEX-PROPOSAL`):** at each `t`, rank scored instruments by the characteristic; **selected =
top tercile (top third by rank)**, rest = the other two thirds. No absolute cut-off. Tercile is a proposal with
no source value; it exists to avoid choosing a numeric threshold after seeing results.
**Other tercile fractions (e.g. top quartile, top half) appear only as a sensitivity table** of O1 and O2 for the
already-registered H1-H6 (PO answer 2); they add no hypothesis and no test to the family, carry no verdict and are not
used to select or to change the primary result. No parameter is fitted or tuned; therefore no train / validation selection takes place. The five folds of §4.3 are used
only to report stability (same-sign check, pr-0.4 §3.3 c).

### 3.3 Hypotheses (written before any run)

Total: **H1-H6 = 6 hypotheses**, each tested on 2 pre-registered outcomes = **12 primary tests**.

| ID | Statement (directional, long-only context) |
|---|---|
| H1 | Instruments in the top tercile of C1 have higher forward 12-month excess return vs the S&P 500 TR than the rest, and a lower forward downside capture |
| H2 | Same for C2 |
| H3 | Same for C3 |
| H4 | Same for C4 |
| H5 | Same for C5 (control for the low-volatility explanation; **no test of H2-H4 versus H5 is defined**, so no claim that H2-H4 are "not informative" is made: H5 is reported side by side and the PO reads the comparison descriptively) |
| H6 | Instruments in the top tercile of **both** C1 and C2 outperform the rest on the same outcomes (combination chosen a priori; no other combination is tried) |

**Primary outcomes** (both pre-registered per hypothesis):

- **O1** median forward 12-month excess return vs S&P 500 TR, selected minus rest (event-study style, §5.1).
- **O2** forward downside capture of the selected group minus of the rest, where group downside capture =
  sum of stock returns over index-down months in the forward window divided by the sum of index returns over the
  same months, pooled over all (instrument, `t`) pairs of the group. (Per-stock forward capture on about 4-5
  down months is too noisy; pooling is a design choice.)

A hypothesis is reported as **"evidence consistent with H"** only if all hold (cut-offs `APEX-PROPOSAL`):
(a) O1 direction as stated and BH-adjusted p <= q = **0.10** (pr-0.4 §3.4) **and** the same test also passes the BY
and Bonferroni sensitivity columns; a hypothesis that passes (a) under BH only is labelled **"weak evidence"** (PO
answer 3), still subject to (b)-(e) and never called "evidence consistent with H"; (b) O2 direction as stated and its own adjusted p reported (O2 is one of the 12 tests and its p-value enters the family; it is a supporting condition, the verdict label is driven by the O1 test, pr-0.4 §3.4); (c) same sign of O1 in >= 2 of 3 Monthly folds (§4.3 Monthly-level blocks
and §5.3 c, which use 2 of 3 for Monthly-level analysis; the Daily-block rule of 4 of 5 does not apply because Part B is
Monthly-level; folds applied to decision dates); (d) O1 exceeds the 95th percentile of the random-subset control (pr-0.4 §5);
(e) the result is not flagged `concentrated`, and the lower bound of the instrument-clustered bootstrap 95 %
interval (§4.4 item 3) is above zero. Otherwise "not supported" or `insufficient sample`. No hypothesis result is
called proof of an edge; failed hypotheses are reported with equal prominence.

**Strategy-level comparison (descriptive, not a hypothesis test).** For each of H1-H6 the reference strategy
is re-run with entries allowed **only** for instruments in the selected set at the most recent completed
month-end `t <= signal date`. Reported against the unfiltered reference (A-run), both benchmarks, net and gross, §5.2
metrics, by year and regime, with the number of hypotheses and runs evaluated next to every figure. Primary
objective as §5.2 (net CAGR / net max drawdown). A deflated Sharpe (L1) is reported with `N_trials = 7`
(six filtered strategies + the unfiltered reference); the report states that cross-trial Sharpe dispersion
is estimated from those seven runs only.

### 3.4 Multiple-testing correction (L1-L5, §5.4)

- Family = the 12 primary tests (6 O1 + 6 O2), all 12 p-values entering the BH / BY / Bonferroni procedures so the
  disclosed test count and the correction agree.
  The verdict rule in pr-0.4 §3.3 reads the adjusted p of the O1 test of each hypothesis; the adjusted p of O2 is
  reported alongside. Correction: **Benjamini-Hochberg FDR at q = 0.10** (L4; PO answer 3); **Benjamini-Yekutieli**
  (L5) reported as the conservative sensitivity because tests are correlated (C1-C5 overlap, same cross-section).
  Bonferroni (12 tests) reported as a third column for transparency. All three `APEX-PROPOSAL`;
  q = 0.10 has no source value.
- p-values come from the instrument-clustered bootstrap (§4.4) with the manifest seed, 2000 resamples
  (`APEX-PROPOSAL (no source value)`). Overlapping forward windows and market-wide time clustering are not
  removed by instrument clustering: results are also shown by calendar year, and this is a stated limitation.
- **Forking-path disclosure (wording for PO review, PO answer 7).** Proposed text, carried unchanged into every
  report page: "The reference configuration and this analysis follow from earlier results (#9) that were already
  known. The hypotheses H1-H6 were fixed before any run of this analysis and were not tuned on any result of it.
  The number of tests is disclosed: 6 hypotheses, 12 primary tests, and the strategy runs listed in pr-0.4 §6. The
  universe consists of current index constituents, so the results are survivor-biased and are optimistic; they are
  an upper bound, not an estimate of live performance." The PO may edit this text; an edit means a new version.
- Every result states: hypotheses = 6, primary tests = 12, strategy runs = as in pr-0.4 §6, total.

## pr-0.4 §4. Integrity additions (extends §6.1-6.2)

| Check | Rule |
|---|---|
| Truncation re-run for new feature code | for each of C1-C5, on a sample of decision dates (20 dates x 50 instruments, seeded; `APEX-PROPOSAL (no source value)`) recompute on data cut at `t`; values must equal the full-data values. Failure stops the task |
| Forward-window leakage | selection at `t` must not read any bar after `t`; outcome windows start at the next bar; a unit test builds a series where the future differs and asserts identical scores |
| No same-close fill | filtered strategy entries use the §3.4 fill rules unchanged |
| One adjustment mode | split + dividend for all runs (D-006 held at reference); characteristics and strategy use the same mode |
| Completed bars only | month-end `t` is a completed Monthly bar; the current partial month is never used |
| Hold-out guard | a test asserts no bar dated >= 2018-01-01 is read for any #20 computation; any open is reported as "burned" |
| Reproducibility | reference run reproduced to hash `7e94ca28...82e5c`; each filtered run repeated once, hashes equal |
| Manifest | §6.2 fields plus `protocol_version = pr-0.4`, `po_approval_ref` (issue comment URL), hypothesis id, characteristic id, `W`, selection rule, bootstrap seed, control seeds; label `RESEARCH — optimistic, survivorship-biased; not product data` |
| Scope | sandbox under `research/**` only; no import from or to `domain/` or production code (D-017 c); no value copied into `01`, `06`, a profile or a fixture |

## pr-0.4 §5. Survivorship and look-ahead handling (decision 4; L8-L11)

- Every table and page carries: "optimistic, survivorship-biased; U0 = current S&P 500 and S&P MidCap 400
  constituents on the snapshot date". States that "quality" in 2000-2017 is partly selected by **survival and
  index membership** (look-ahead via the constituent list, L8) and may reflect that rather than behaviour.
- **Control 1:** equal-weight buy-and-hold of U0 (§4.1), already in #9 (18.1 % CAGR).
- **Control 2 (random subset of the same size):** at each `t`, draw a random third of the scored instruments
  (same size as the selected tercile, same eligibility), 100 independent draws (`APEX-PROPOSAL (no source value)`;
  gives a p-value resolution of 1/101), seeds recorded. Used for outcome O1 (selection vs random-subset
  distribution) and, via 100 strategy runs, for the strategy-level comparison. A second control set of the same
  design is drawn for H6's smaller selected set (size equals the H6 selected set at each date and varies by date;
  100 draws).
- A selected group beating "rest" but not the random control is described as "no evidence beyond the
  universe's own bias".
- **Reading with #16:** if a survivorship-free universe is later available, H1-H6 would be re-run unchanged
  (same definitions); a result that disappears there is attributed to survivorship / membership look-ahead.
  The size of the effect cannot be inferred from the sources above (L8-L11 differ in market and asset class).
  No correction is applied.

## pr-0.4 §6. Run budget (decision 3; reference ceiling 800)

Derived from the number of hypotheses and controls above, counted in strategy runs like §3.11:

| Block | Runs | Derivation |
|---|---|---|
| A-ref | 1 | reference run, hash check |
| A-repeat | 1 | reproducibility (§6.1) |
| A-gross | 1 | all costs set to 0 (portfolio-level gross, table A2) |
| B-filtered | 6 | H1-H6, one filtered strategy each |
| B-repeat | 6 | one repeat per filtered run (hash equality) |
| B-cost | 6 | each filtered strategy at 2x costs (`cm-0.1`, §5.5 sensitivity, flag `cost-sensitive`) |
| B-random | 200 | 100 random-subset strategy runs (tercile size) + 100 for the H6-size subset (pr-0.4 §5) |
| **Total** | **221** | |

**Cap = 221 runs** (below the 800 reference ceiling). No contingency: any extra run, hypothesis, characteristic,
window length or tercile variant requires a version bump (`pr-0.5`) and a new PO approval. Part B event-study
tests (O1, O2) are computed from price tables, not strategy runs, and are not in the run count; they are in the
test count (12). `APEX-PROPOSAL (no source value)` for the 100-draw size.

## pr-0.4 §7. Deliverables and next steps

After PO approval by name: run phase in the order Part A, then Part B; results, per-hypothesis tables and
manifests in `docs/parameter-research/results/a0.6c/**`; raw data and per-run trades gitignored. Approval comment
URL goes into every manifest.

## pr-0.4 §8. Open questions for the PO: answered (issue #20, comment 7302402148)

All nine questions were answered by the PO; this section records the answers and where they are applied. The
protocol itself stays unapproved until the PO approves `pr-0.4` by name.

| # | Question | PO answer | Applied in |
|---|---|---|---|
| 1 | `W` = 36 months, forward window = 12 months | Accepted; report instrument availability per date | pr-0.4 §3.1 |
| 2 | Tercile selection | Accepted; other fractions only as a sensitivity table, no new hypotheses | pr-0.4 §3.2 |
| 3 | FDR level and reporting | BH q = 0.10 primary; BY and Bonferroni as sensitivity columns; BH-only passes labelled "weak evidence" | pr-0.4 §3.3, §3.4 |
| 4 | "Market decline" definition | Negative S&P 500 TR months accepted; SC-063 stays diagnostic; add a descriptive table of the worst 10-20 % months (not a hypothesis) | pr-0.4 §2a, §3.1 |
| 5 | H1-H6 | Accepted | pr-0.4 §3.3 |
| 6 | 100 draws, 221-run cap | Accepted; any extra run needs `pr-0.5` | pr-0.4 §5, §6 |
| 7 | Forking-path wording | PO reviews the text directly; must state hypotheses fixed before runs, number of tests disclosed, survivor-biased results optimistic | pr-0.4 §3.4 |
| 8 | Separate file `protocol-pr-0.4.md` | Confirmed; issue body updated to match | pr-0.4 §0 note |
| 9 | Citation verification | Verify the BH paper title and the Ang et al. journal volume before any report cites them (run phase); verify or drop the "~1.4 %/yr" figure | pr-0.4 §1.1, §1.2 (figure dropped); report phase task |

## pr-0.4 §9. Change log (this file)

| Version | Date | Change |
|---|---|---|
| `pr-0.4` | 2026-12-01 | New (A0.6c, issue #20): research sources, Part A attribution tables, hypotheses H1-H6, characteristics C1-C5, definitions of market decline / outperform, multiple-testing plan, integrity additions, survivorship controls, run budget 221. `pr-0.3` unchanged. No threshold accepted, no M-xxx upgraded, no D-xxx closed. |
| `pr-0.4` rev. 2 | 2026-12-01 | Docs only, no run: PO answers to §8 applied (worst-months table §2a, availability per date, sensitivity-only tercile fractions, "weak evidence" label for BH-only passes, forking-path wording, §8 closed) and QA notes (L6 sign caveat, BH/O2 p-value handling, H5 claim removed, fold rule aligned to Monthly 2 of 3, unverified figures dropped). Test count, budget (221) and hypotheses unchanged. |
| `pr-0.4` rev. 2a | 2026-12-01 | Docs only: §2a clarification that the worst-10 % months table (about 22 months) always carries the `insufficient sample` flag (PO approval condition, issue #20). No threshold, hypothesis, test or budget change; revision 2 content otherwise unchanged and approved. |
