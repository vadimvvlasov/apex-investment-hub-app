# Protocol bump `pr-0.5` — A0.6f (exit losses and cash-skip attribution)

| | |
|---|---|
| **Task** | A0.6f — Exit losses and cash-skip attribution follow-up (issue #23). Parent protocols: [`protocol.md`](protocol.md) `pr-0.3` and [`protocol-pr-0.4.md`](protocol-pr-0.4.md) `pr-0.4` (content of both unchanged; this file extends them). |
| **Status** | `APEX-PROPOSAL / draft for PO`, revision 1, not approved. **Gate 2: no run, no experiment code execution on real data and no hold-out access until the PO approves `pr-0.5` by name in an issue #23 comment.** Any PO edit = new revision or version (`pr-0.6` is reserved for #17 if it runs in parallel). |
| **Prepared** | 2026-12-01 |
| **Binding input** | PO answers at G1 (issue #23, comment <https://github.com/vadimvvlasov/apex-investment-hub-app/issues/23#issuecomment-7303940046>), items 1-7; PM grooming comment (issue #23, comment 7303831817). |

> **This bump accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision** (`00` §0.1).
> Every what-if value is already registered in `pr-0.3` §3.6-3.8 (cited `SC-xxx` / `DX-xx` or
> `APEX-PROPOSAL (no source value)` as there) or is a rank-only rule over data known at the signal bar
> (`APEX-PROPOSAL (no source value)`). No new numeric threshold is introduced; reporting bins in pr-0.5 §2 are
> descriptive and decide nothing. Nothing here may be copied into `01`, `06`, a Strategy Profile, a screener
> rule or a fixture. Evidence only.

Conventions as in `protocol.md` §1. Sections cited as `§n` without a file name refer to `protocol.md`
(`pr-0.3`); `pr-0.4 §n` refers to `protocol-pr-0.4.md`; sections of this file are `pr-0.5 §n`.

## pr-0.5 §0. Binding PO answers (issue #23, G1 approval comment)

| # | PO answer | Where applied |
|---|---|---|
| 1 | #18 is renamed (not #23); #23 keeps A0.6f | housekeeping, not in this file |
| 2 | Protocol file `pr-0.5` / `protocol-pr-0.5.md`; #17, if parallel, takes `pr-0.6` | this file |
| 3 | Run budget derived from the protocol (hypotheses x configs, reuse by hash), ceiling 800, fixed before runs | pr-0.5 §6 |
| 4 | Hypotheses: exit-model alternatives from `pr-0.3` §3.7 values only; rank-only entry ordering of cash-limited candidates (`APEX-PROPOSAL`). Descriptive only: relaxed-cash upper bound, oracle orderings ("oracle, not a rule"). Sizing (§3.8) excluded | pr-0.5 §3, §2 |
| 5 | End-of-data positions marked to last close; P&L reported with and without them as a descriptive table; no end-date sensitivity | pr-0.5 §2 |
| 6 | Labelled U0 analysis with controls is enough; #16 is a later re-check | pr-0.5 §5 |
| 7 | Results in `docs/parameter-research/results/a0.6f/`; separate protocol file | pr-0.5 §7 |

## pr-0.5 §1. Scope and fixed inputs

- Reference configuration: `pr-0.3` §3.12 on snapshot `snap-20261201-aaa4b532` (sha256 `aaa4b5325aca94cd29095c6f344400b1575ac9e85eeb6a824b2aa04efa4fafa7`, re-verified, no re-fetch). Development period 2000-01..2017-12 only. Cost model `cm-0.1`.
- **First step of the run phase:** reproduce the reference output hash `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c`. A mismatch stops the task.
- **Tie-out to #20 Part A** (differences explained): 586 filled trades, 1,528 entry candidates, 939 skipped for cash, 3 skipped by risk caps, about 93 % of MFE given back, 10 end-of-data positions = 62 % of net P&L, top-5 instruments = 84.5 %.
- Reference facts the design relies on (read from the sandbox code, `research/src/apexres/runner.py`): candidate trades are produced independently of portfolio state; the portfolio replay accepts or skips candidates in order of fill bar, with same-bar ties broken by a fixed pseudo-random ticker priority (sha1 of the symbol). Therefore entry ordering can only change outcomes **among candidates that fill on the same bar**, and only when cash does not cover all of them (see pr-0.5 §3.2).
- Exit types that occur in the reference: 576 close-below-stop, 10 end-of-data. By-exit-type cells are mostly degenerate and show `insufficient sample`.
- Out of scope (issue #23): sizing / risk caps (`pr-0.3` §3.8), `STRUCTURE_SUPPORT` and key-level exits (#17), fundamentals (#21), a survivorship-free universe (#16), production re-run (#15), defaults (#18), price-derived quality selection (H1-H6 of `pr-0.4`, not re-run), the 2018+ hold-out.

## pr-0.5 §2. Descriptive tables (no hypothesis; not in the multiple-testing count)

All tables are reported with trade counts; any cell with < 30 trades shows `insufficient sample` (§4.4), never zero.
Reporting bins below are `APEX-PROPOSAL (no source value)`, fixed here before any run, descriptive only, and are
not decision thresholds.

**Exit side (reference run, development period):**

| Table | Definition |
|---|---|
| E1 MFE / MAE capture by exit type | MFE and MAE in R and %, realised R, share of MFE given back (as #20 A5), by exit type (2 types occur) and for all trades |
| E2 Stop distance vs realised loss | initial stop distance as % of fill, in quartiles of the 586 filled trades; realised loss in R, share of exits with fill below the stop level, stop slippage in R |
| E3 Holding-period profile | trading days held, bins <= 10, 11-20, 21-40, 41-80, 81-160, > 160; trades, net P&L, expectancy R per bin |
| E4 MFE profile | MFE in R, bins 0-1, 1-2, 2-4, 4-8, > 8; share given back per bin |
| E5 End-of-data positions | closed trades only versus including the 10 end-of-data positions marked to the last close (2017-12-29): trades, net P&L, expectancy R, top-5 share; the end-of-data positions listed individually. No end-date sensitivity (PO answer 5) |
| E6 Alternative exit models, descriptive | all 35 `pr-0.3` §3.11 block X runs from #9 (reused by hash, pr-0.5 §6) side by side with the reference at `cm-0.1`, gross and net, with the number of configurations evaluated; only the four registered in pr-0.5 §3.1 carry a verdict |

**Cash-skip side (reference run):**

| Table | Definition |
|---|---|
| S1 When skips arose | the 939 cash-skipped candidates by calendar year, by number of open positions at the fill bar (bins 0-4, 5-9, 10-14, >= 15) and by share of capital invested at the fill bar (bins 0-25, 25-50, 50-75, 75-100 %) |
| S2 Skipped versus filled, signal-bar information only | medians (no p-values, no tests) of: initial stop distance as % of the trigger level (reference ATR(7) x 4 at the signal bar), C1 relative strength and C5 volatility (`pr-0.4` §3.1 definitions at the latest completed month-end <= signal bar), for skipped and filled candidates. Candidates with an `unknown` value are counted and shown separately |
| S3 Counterfactual outcome of skipped candidates | outcome of the candidate trade with stop and exit rules unchanged (pre-cost R multiple and net of `cm-0.1` costs), labelled **"counterfactual, not realised"**. A candidate that has not exited by 2017-12-29 is **censored**: marked to last close, flagged `censored`, never counted as realised. **Not summed into a P&L claim**: a changed fill changes later cash, so only a full portfolio re-run (pr-0.5 §3.2, §4) may be read as an effect |
| S4 Same-bar contests | number of fill bars with >= 2 candidates; of those, bars where at least one candidate was skipped for cash and at least one other was accepted ("mixed bars", the only bars where ordering can matter); candidates affected |
| S5 Relaxed-cash upper bound | one portfolio run with the cash constraint removed (all other rules unchanged, no leverage claim): number of fills, net CAGR, max drawdown, expectancy R. **Descriptive upper bound, not a rule, not a hypothesis** |
| S6 Oracle orderings | two portfolio runs ordering the candidates of each fill bar by their realised pre-cost R multiple, best first and worst first (uses future information). **"Oracle, not a rule" / upper and lower bracket only**, never a hypothesis, never achievable; manifest label `ORACLE-NOT-A-RULE` |

## pr-0.5 §3. Pre-registered hypotheses (written before any run)

Total: **H-F1..H-F7 = 7 hypotheses**, each with 2 pre-registered outcomes = **14 primary tests**.
Direction is stated for each; long-only context (D-013 `no`).

### 3.1 Exit-model alternatives (H-F1..H-F4), family X (`pr-0.3` §3.7)

Comparator = the reference exit (model 1: ATR trail only, preset S-2 ATR(7) x 4, `[SC-026, SC-025, example]`).
The four alternatives are exit models (2)-(5) of §3.7. Their free values are fixed here by the `pr-0.3` §3.12
selection rule, applied to the §3.7 grid and not to #9 results: SMA50 consecutive closes = **2** (M, middle of
1 / 2 / 3, `APEX-PROPOSAL (no source value)`); Donchian breaks = **2** (S, the only cited value, SC-084);
Donchian period 20 `[SC-083]`; ATR component in the combinations = the reference ATR(7) x 4 (S-2). Every other
§3.7 variant (SMA closes 1 and 3, Donchian 1 break, ATR presets other than S-2) is descriptive only (table E6),
carries no verdict and is not in the family.

| ID | Alternative exit model (all other reference settings unchanged) | Source tag | Direction |
|---|---|---|---|
| H-F1 | model 2: Daily SMA50 breach only, 2 consecutive closes below | `[M-013 as written; source questioned, DX-02]`; closes = 2 `APEX-PROPOSAL (no source value)` | net expectancy R higher than the reference; share of MFE given back lower |
| H-F2 | model 3: Donchian 20-day low trail only, 2 breaks | `[SC-083, SC-084, rule, PO-spot-checked (Q5), (Q5-r2, audio)]` | as H-F1 |
| H-F3 | model 4: first of ATR(7) x 4 trail or SMA50 breach (2 closes) | combination `APEX-PROPOSAL (no source value)`; components cited | as H-F1 |
| H-F4 | model 5: first of ATR(7) x 4 trail or Donchian 20-low (2 breaks) | combination `APEX-PROPOSAL (no source value)`; components cited | as H-F1 |

Outcomes (both pre-registered per hypothesis; statistic computed for the alternative arm minus the reference arm):

- **O1** net expectancy in R per trade (the `pr-0.3` §5.2 primary objective for trade blocks), all trades with end-of-data positions marked to the last close.
- **O2** share of MFE given back (sum over trades of (MFE R minus realised R) divided by sum of MFE R, as in #20 A5), lower is better.

### 3.2 Entry ordering of cash-limited candidates (H-F5..H-F7), rank-only

Rule family (`APEX-PROPOSAL (no source value)`): among candidates that fill on the same bar, the portfolio
replay accepts them in order of an **ordering key computed only from bars <= the signal bar** instead of the
reference pseudo-random ticker priority. Equal keys fall back to the reference priority (deterministic; the
number of ties is reported). A key that cannot be computed is `unknown`, ranked last, and counted. Every
variant is a full portfolio re-run (not summed skipped-trade P&L). The keys use definitions already registered
in `pr-0.3` §3.6 / `pr-0.4` §3.1, so no new window or threshold is introduced.

| ID | Ordering key (best first) | Rationale (not a source value) | Direction |
|---|---|---|---|
| H-F5 | widest initial stop as % of the trigger level (reference ATR(7) x 4 at the signal bar), equivalent to the smallest cash required per candidate under risk-based sizing | more candidates fit in the same cash | net expectancy R and net CAGR / max drawdown higher than the reference |
| H-F6 | highest C1 relative strength (`pr-0.4` §3.1: stock minus S&P 500 TR compounded return over 36 months at the latest completed month-end <= signal bar) | leaders first | as H-F5 |
| H-F7 | lowest C5 volatility (`pr-0.4` §3.1: 36 monthly returns, same timing) | calmer names first | as H-F5 |

Outcomes:

- **O1** net expectancy in R per trade over the filled trades (end-of-data marked to last close).
- **O2** net CAGR / |net max drawdown| (the `pr-0.3` §5.2 primary objective for portfolio runs).

**Precondition (stated now, evaluated from table S4 before any ordering run).** Ordering can only matter on
mixed bars. If S4 shows fewer than **30** mixed bars (the `pr-0.3` §4.4 minimum, no new number), H-F5..H-F7
are reported `insufficient sample`, no ordering run is made, and the budget in pr-0.5 §6 shrinks by the
ordering rows; the count of hypotheses stays 7 and the family size stays 14 (the 6 ordering tests carry
`insufficient sample` and are not given p-values).

**Controls for H-F5..H-F7.** Random ordering: 100 independent draws (`APEX-PROPOSAL (no source value)`, p-value
resolution 1/101, same design as `pr-0.4` §5 control 2) of a random priority replacing the reference priority on
the same candidates, seeds recorded; one set of 100 serves all three hypotheses. The reference's own
pseudo-random priority is one draw of the same kind. Equal-weight buy-and-hold of U0 (18.09 % CAGR, #9) is
reported next to every strategy-level figure.

### 3.3 Statistical test and verdict rule (all seven hypotheses)

- **p-values.** O1 and O2 of H-F1..H-F4, and O1 of H-F5..H-F7: instrument-clustered bootstrap (`pr-0.3` §4.4 item 3), 2000 resamples (`APEX-PROPOSAL (no source value)`), manifest seed. The same resampled instrument set is applied to both arms; the statistic is computed on the trades of the resampled instruments in each arm; one-sided p = (1 + number of resamples with difference not in the stated direction) / 2001. O2 of H-F5..H-F7 is a portfolio-level ratio with no per-trade sampling: its p-value is (1 + number of the 100 random-order draws with a value >= the rule's value) / 101.
- **Minimum sample.** An arm with < 30 trades gives `insufficient sample` for that test, with no p-value; the test stays in the family count.
- **Family and correction (reused from `pr-0.4` §3.4).** The family is the **14** primary tests; all 14 p-values enter the procedures. **Benjamini-Hochberg FDR at q = 0.10** is primary (L4); **Benjamini-Yekutieli** (L5) and **Bonferroni (14 tests)** are sensitivity columns; the verdict reads the adjusted p of O1, O2's adjusted p is reported alongside. A test that is `insufficient sample` is excluded from the procedures and the number of excluded tests is stated.
- **Labels.** "Evidence consistent with H" only if all of (a)-(g) hold. A pass of (a) under BH only (BY or Bonferroni fails), with (b)-(g) holding, is **"weak evidence"** (never "evidence consistent with H"). Otherwise "not supported" or `insufficient sample`. No result is called proof of an edge or a recommendation; failed hypotheses get equal prominence.
  - (a) O1 in the stated direction and BH-adjusted p <= **0.10**, and also passes BY and Bonferroni.
  - (b) O2 in the stated direction; its own adjusted p reported (supporting condition).
  - (c) Same sign of the O1 difference in at least **4 of 5** Daily validation windows (2008-09, 2010-11, 2012-13, 2014-15, 2016-17, `pr-0.3` §4.3 and §5.3 c, by entry date). A window with < 30 trades in either arm is `insufficient sample`; fewer than 4 evaluable windows means (c) fails.
  - (d) Same sign of the O1 difference at **2x costs** (`cm-0.1` sensitivity); otherwise flag `cost-sensitive` and (d) fails.
  - (e) **Control.** H-F5..H-F7: O1 exceeds the 95th percentile of the 100 random-order draws; if not, the label is "no evidence beyond the universe's own bias". H-F1..H-F4: the comparator is the unchanged reference (it is the tested difference), so (e) is satisfied by (a); the equal-weight U0 comparison is reported as context.
  - (f) **End-of-data robustness.** Same sign of the O1 difference computed on closed trades only (end-of-data positions excluded in both arms). Needed because 10 positions carry 62 % of the reference net P&L.
  - (g) **Concentration robustness.** Same sign of the O1 difference with the top 1 and the top 5 instruments (by net P&L in the reference arm) removed from both arms (`pr-0.3` §5.4). The `concentrated` flag (top-5 share > 50 %) is reported for every arm next to the verdict, and is not itself a gate.
- **Strategy-level metrics** (reported, not optimised): `pr-0.3` §5.2 set, net and gross (gross from logged per-trade fields; the portfolio-level zero-cost figure is the #9 `ref/cost0.0x` run, hash `656a56b9...`, reused), by year and regime. Deflated Sharpe (L1) is reported with `N_trials` = **8** (the reference, 4 exit alternatives, 3 orderings); the random-order draws are controls, not trials; dispersion is estimated from those 8 runs only, and the report also states that #9 evaluated 755 configurations before.

### 3.4 Forking-path disclosure (extends `pr-0.4` §3.4; wording for PO review)

Proposed text, carried unchanged into every report page:

> "The reference configuration and this analysis follow from earlier results that were already known: the #9
> block X (exit hierarchy) and block R results, and the #20 Part A figures (about 93 % of MFE given back, 10
> end-of-data positions carrying 62 % of net P&L, 939 of 1,528 candidates skipped for lack of cash) were seen
> before the hypotheses H-F1..H-F7 were written. In #9 the Donchian-20, 2-break exit was the best-ranked block X
> configuration by expectancy and was flagged as an isolated peak; the variants fixed in this protocol follow
> the `pr-0.3` §3.12 selection rule applied to the grid, but they are not independent of results already seen.
> The hypotheses were fixed before any run of this analysis and were not tuned on any result of it. The number
> of tests is disclosed: 7 hypotheses, 14 primary tests, and the strategy runs listed in pr-0.5 §6. The universe
> consists of current index constituents, so the results are survivor-biased and optimistic; they are an upper
> bound, not an estimate of live performance."

The PO may edit this text; an edit means a new revision. Every result states: hypotheses = 7, primary tests = 14,
strategy runs = as in pr-0.5 §6, total.

## pr-0.5 §4. Integrity additions (extends `pr-0.3` §6.1-6.2 and `pr-0.4` §4)

| Check | Rule |
|---|---|
| Reference first | reference hash `7e94ca28...82e5c` reproduced before any other run; mismatch stops the task |
| Reused runs | each reused #9 / #20 run (pr-0.5 §6) is re-executed once at the A0.6f commit and its output hash must equal the recorded hash; any mismatch stops the task |
| Ordering keys at the signal bar | for each key (stop %, C1, C5) a truncation re-run on a seeded sample (20 dates x 50 instruments, as `pr-0.4` §4) must equal the full-data value; a unit test builds a series whose future differs and asserts identical keys and identical ordering |
| Oracle isolation | oracle orderings live in a separate function that is not selectable as a hypothesis rule; their manifests carry `ORACLE-NOT-A-RULE`; a test asserts no hypothesis run uses a key built from post-signal data |
| No same-close fill, one adjustment mode, completed bars only | as `pr-0.4` §4; split + dividend for every run (D-006 held at reference) |
| Awkward cases (tested) | only two exit types (degenerate cells show `insufficient sample`); equal ordering keys (deterministic fallback, counted); censored counterfactuals (flagged, never realised); unknown bar or key (reported `unknown`, ranked last, no mock fallback) |
| Hold-out guard | a test asserts no bar dated >= 2018-01-01 is read for any #23 computation; any open is reported "burned" |
| Reproducibility | every new non-control run is repeated once and the hashes compared (budget rows marked "repeat"); control draws record their seeds |
| Manifest | §6.2 fields plus `protocol_version = pr-0.5`, `po_approval_ref` (issue #23 approval comment URL), hypothesis id, key id, seeds; label `RESEARCH — optimistic, survivorship-biased; not product data` |
| Scope | sandbox under `research/**` only; no import from or to `domain/` or production code (D-017 c); no value copied into `01`, `06`, a profile or a fixture; `pr-0.3` and `pr-0.4` values unchanged |

## pr-0.5 §5. Survivorship and look-ahead handling

- Every table and page carries: "optimistic, survivorship-biased; U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date" (D-017 caveats a-d).
- **Direction of the bias for these questions.** Candidates, skipped candidates and stopped-out names all come from today's index members, i.e. from survivors and past winners (L8-L11). Counterfactual outcomes of skipped candidates and any alternative-exit or ordering result are therefore **likely too favourable**; the give-back figures describe survivors only. The sources checked in `pr-0.4` §1 give no transferable magnitude; **no magnitude is inferred and no correction is applied.**
- **Controls:** equal-weight buy-and-hold of U0 (context for every strategy figure); the 100-draw random-order control for H-F5..H-F7 (`pr-0.4` §5 control 2 design); the unchanged reference for H-F1..H-F4. A result that does not beat its control is "no evidence beyond the universe's own bias".
- **Reading with #16:** every analysis and hypothesis here is defined so it can be re-run unchanged on a survivorship-free universe; a result that disappears there is attributed to survivorship and membership look-ahead. #16 is not a blocker. No result is a recommendation, and no result adopts an exit, ordering or sizing rule (that needs a PO decision, #18 and later).
- **Hold-out 2018+ is closed:** not opened, not loaded; opening it needs a PO-frozen shortlist (`pr-0.3` §4.2), which does not exist.

## pr-0.5 §6. Run budget (PO answer 3; reference ceiling 800)

Derived from the hypothesis list; a run = one configuration x one data mode x one cost multiplier, as `pr-0.3` §3.11.
**Reused = identical output hash**: the run exists in #9 / #20 with a recorded hash (`results/run_index.csv`,
`results/a0.6c/run_index.csv`); it is not a new configuration, but it is re-executed once at the A0.6f commit and
must reproduce that hash (pr-0.5 §4), so it is counted against the cap as a verification run (conservative).

| Block | Runs | New / reused | Derivation |
|---|---|---|---|
| R-ref | 1 | reused (#9 run 616 = `m1/atr7x4`, #20 A-ref, hash `7e94ca28...`) | reference hash check |
| R-ref-2x | 1 | reused (#9 run 754 `ref/cost2.0x`, hash `9e1e655f...`) | comparator for condition (d) |
| X-1x | 4 | reused (#9 runs 619 `m2/sma2` `c513e8b0...`, 622 `m3/donch2` `b9ddf49f...`, 633 `m4/atr7x4/sma2` `329187ce...`, 645 `m5/atr7x4/donch2` `693b5188...`) | H-F1..H-F4 at `cm-0.1`; the other 31 #9 block X runs are read from their stored outputs for table E6 (not re-executed, no budget) |
| X-2x | 4 | new | H-F1..H-F4 at 2x costs, condition (d) |
| O-1x | 3 | new | H-F5..H-F7 at `cm-0.1` |
| O-repeat | 3 | new | one repeat per ordering run (hash equality) |
| O-2x | 3 | new | H-F5..H-F7 at 2x costs |
| O-random | 100 | new | 100 random-order draws, shared by H-F5..H-F7 |
| D-desc | 3 | new | S5 relaxed cash (1), S6 oracle best and worst first (2) |
| D-repeat | 3 | new | one repeat per descriptive run |
| **Total** | **125** | 6 reused (verification), 119 new | |

**Cap = 125 runs** (below the 800 reference ceiling). No contingency: any extra run, hypothesis, key,
variant, window or cost level needs a version bump and a new PO approval. If the S4 precondition (pr-0.5 §3.2) is not met, the
ordering rows (O-1x, O-repeat, O-2x, O-random) are not executed and the cap falls to 16 (6 reused, 4 X-2x, 3 D-desc, 3 D-repeat); it is never raised. Descriptive tables
S1-S4, E1-E5 and the bootstrap tests are computed from stored trade logs and are not strategy runs. The gross
column of the exit and ordering strategies is derived from logged per-trade fields (no extra runs).

## pr-0.5 §7. Deliverables

After PO approval by name (comment URL linked in the issue and written in every manifest), the run phase follows
in this order: reference hash, Part A tie-out, E and S tables, S4 precondition, H-F1..H-F4, H-F5..H-F7 with
controls, S5 and S6.

- `docs/parameter-research/protocol-pr-0.5.md` (this file) and a change-log row plus pointer in `protocol.md` §9; no edit of `pr-0.3` / `pr-0.4` values.
- Sandbox code and tests under `research/**` (`uv run pytest`, `uv run ruff check` pass).
- Report, tables and manifests under `docs/parameter-research/results/a0.6f/`; existing `results/a0.6c/` unchanged. Raw data, snapshots and per-run trades stay in gitignored `research/data` and `research/runs`.
- An A0.6f entry in `docs/05-IMPLEMENTATION-BACKLOG.md`. `01` and `06` unchanged.

## pr-0.5 §8. Points for PO attention when approving

1. **Verdict conditions (f), (g) are new** (pr-0.4 gated on the `concentrated` flag). The reference is `concentrated` (top-5 = 84.5 %); making the flag a gate would make "evidence consistent with H" unreachable by construction. Proposed: report the flag, gate on sign stability with top-1 / top-5 removed and with end-of-data excluded. The PO may revert to the pr-0.4 gate.
2. **Ordering scope is narrow by design:** only same-bar candidates can be re-ordered without changing the candidate set or using future data. The precondition (S4, < 30 mixed bars) may remove H-F5..H-F7 from the run list.
3. **Free values of the exit alternatives** (SMA closes 2, Donchian breaks 2) follow the §3.12 rule, but coincide with a #9 configuration that ranked first (disclosed in the forking-path text). Other variants stay descriptive.
4. **Reused runs are re-executed for hash verification** and counted in the cap (6 of 125).
5. D-014 is OPEN in `06` while `pr-0.3` treats it as `no`; kept as written (no fundamentals used).

## pr-0.5 §9. Change log (this file)

| Version | Date | Change |
|---|---|---|
| `pr-0.5` | 2026-12-01 | New (A0.6f, issue #23): descriptive tables E1-E6, S1-S6; hypotheses H-F1..H-F7 (4 exit-model alternatives from `pr-0.3` §3.7, 3 rank-only entry orderings), 14 primary tests, BH / BY / Bonferroni plan reused from `pr-0.4` §3.4, verdict rule, forking-path text, integrity additions, survivorship text, run budget 125. `pr-0.3` and `pr-0.4` unchanged. No threshold accepted, no M-xxx upgraded, no D-xxx closed. Draft, not approved. |
