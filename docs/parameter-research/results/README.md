# A0.6b parameter research: evidence report (protocol pr-0.3)

> **RESEARCH — optimistic, survivorship-biased; not product data.** Evidence only. This report recommends no default value, changes no M-xxx / D-xxx status, invents no threshold and proves no edge (`00` §0.1, §12.2). All results are optimistic and survivorship-biased: universe U0 is the *current* S&P 500 + S&P 400 constituents, no delisted names, free provider data (D-017). Judge robustness, not absolute returns. Development period 2000-01..2017-12 only; the hold-out was **not opened** (not loaded into memory; guard test below).

## 1. What was run

- Protocol `pr-0.3`, approved by the PO at G1 of issue #9; batch authorised by the PO comment "go" (issue #9).
- Data snapshot `snap-20261201-aaa4b532`, sha256 `aaa4b5325aca94cd29095c6f344400b1575ac9e85eeb6a824b2aa04efa4fafa7`, provider yfinance (Yahoo Finance, unofficial; personal research only, D-017) (yfinance 1.8.0), fetched 2026-12-01T04:14:37+00:00, universe U0, 903 tickers (current S&P 500 + S&P 400 constituents, Wikipedia lists; see snapshot manifest).
- Code: sandbox commit `6009a0c02f421bc701933b45be5dd2004423bb96`; `dirty` flag in all manifests: False. The batch was re-run in full from a clean committed tree after removing the per-process `configs_evaluated_in_block` counter from `output_hash` (QA note 1): the hash of an event-block run (P, B, F) no longer depends on run order; the counter is kept in the manifest as `configs_evaluated_in_block_so_far` (disclosure only, not hashed). Metrics and portfolio-block hashes are unchanged by that fix.
- **755 runs executed** (budget cap 800; planned pre-shortlist batch 755): B=126, C=108, D=1, F=243, G=14, H=1, K=2, P=90, R=90, S=45, X=35.
- **Not executed (by design):** the shortlist re-runs of blocks D and K (up to 10 + 10 + 20 = 30 runs) and the single hold-out opening need a PO-frozen shortlist of at most 10 configurations (protocol §4.2, §3.11). No shortlist exists yet. Executed plus reserved runs stay within the 800 budget.
- Timing: sum of per-run seconds 230.0 s (one process, one machine; panel loaded once per adjustment mode and reused, derived signal arrays cached across runs). Integrity checks 39.9 s. The cold single-run benchmark was 11.7 s (issue #9 comment), projection was ~36 min.
- Panel end: 2017-12-29. Manifest `periods.holdout` in every run: "NOT OPENED (2018-01..; not loaded)".

## 2. Multiple-testing disclosure (§3.11, §5.4)

Every number below is the best or a member of a set of configurations that were all looked at: **755 configurations evaluated in total**, per block: B 126, C 108, D 1, F 243, G 14, H 1, K 2, P 90, R 90, S 45, X 35. Blocks are evaluated independently around the reference configuration (one-at-a-time and factorial designs per §3.11), so the 'best of block' figures are maxima over 14 to 243 candidates. No deflated-Sharpe adjustment was applied; none is claimed. Walk-forward results are the per-fold validation values of the train-best configuration (see the block files); they are not pooled re-computations.

## 3. Reference configuration and benchmarks (§3.12, §4.1)

Reference configuration (research anchor, not a default). Development window 2000-01..2017-12, net of cost model `cm-0.1`, long-only.

| metric | reference (net) |
|---|---|
| trades / legs | 586 |
| net CAGR | 2.00 % |
| gross CAGR (cost multiplier 0) | 3.41 % |
| total return | 42.64 % |
| max drawdown | -36.14 % |
| volatility / Sharpe / Sortino (rf 0, 252 d) | 9.35 % / 0.26 / 0.35 |
| expectancy (R per trade) | 0.0977 |
| profit factor | 1.24 |
| share of days with an open position | 90.4 % |
| top-5 instruments' share of net P&L | 84.5 % (`concentrated`, > 50 %) |
| expectancy R without top-1 / top-5 instruments | 0.0827 / 0.0303 |

| benchmark (development window) | CAGR | max drawdown | reference excess CAGR | beta | correlation |
|---|---|---|---|---|---|
| S&P 500 total return (benchmark 1, `^SP500TR`) | 5.41 % | -55.25 % | -3.42 % | 0.23 | 0.46 |
| Equal-weight buy-and-hold of U0 (benchmark 2) | 18.09 % | -53.56 % | -16.10 % | 0.21 | 0.47 |

The equal-weight U0 benchmark shares the strategy's survivorship bias; the difference is less biased than either absolute figure. Reference run output hash (runs #755 and the integrity re-runs): `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c`; identical to the benchmark reference hash of the cold benchmark run.

### Data basis (block D, §3.10) and cost sensitivity (block K, §5.5)

| run | net CAGR | max DD | expectancy R | trades |
|---|---|---|---|---|
| split+dividend (reference) | 2.00 % | -36.14 % | 0.0977 | 586 |
| split only | -0.45 % | -42.77 % | -0.0148 | 565 |
| cost multiplier 0x | 3.41 % | -33.46 % | 0.1821 | 587 |
| cost multiplier 1x (reference) | 2.00 % | -36.14 % | 0.0977 | 586 |
| cost multiplier 2x | 0.64 % | -41.39 % | 0.0515 | 596 |

Cost sensitivity flag at 2x costs (§5.5; leaves the 20 % band or changes sign): expectancy R `cost-sensitive`, CAGR / max DD `cost-sensitive`. Shortlist (<= 10) cost and data-mode re-runs are pending the PO shortlist.

### Regime split of the reference trades (diagnostic only, §5.4)

Entry-day S&P 500 close vs weekly SMA200 (SC-063 reading). Not a filter, not a recommendation.

| regime at entry | trades | expectancy R | win rate | median trade return |
|---|---|---|---|---|
| bull (S&P 500 close > weekly SMA200) | 471 | 0.1198 | 0.380 | -2.35 % |
| not bull | 115 | 0.0072 | 0.417 | -2.66 % |

## 4. Results by block

Per-configuration tables, folds, plateau flags, heat maps and the walk-forward table are in `blocks/<block>.md`. Primary objectives are the pre-registered ones (§5.2): median 12-month excess return vs S&P 500 (P, B), median 60-day excess return (F), net expectancy in R (C, S, X) and net CAGR / max drawdown (R, G). Cells with < 30 events/trades are `insufficient sample`, never zero or pass.

| block | runs | primary | best configuration (dev) | best value | best flagged | plateau-passing configs | runs with `ins.` dev / any fold | fold-to-fold Spearman (unstable < 0.3) | train-best below validation median (folds) | `concentrated` |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 x P2 Phase 1/2 proxy (D-001, D-002) | 90 | exc_12m | #66 `P1[dur24]xP2[n12w20]` | 0.0555 | `isolated peak` | 79 | 0 / 8 | -0.20*, 0.35 | 3/3 | - |
| B Phase 3 breakout (D-003) | 126 | exc_12m | #135 `close/buf3.0/cl1/vol1.5` | 0.0494 | `isolated peak` | 114 | 0 / 9 | -0.17*, 0.07* | 3/3 | - |
| C Phase 4 / entry (D-004, D-007) | 108 | expectancy_r | #282 `defB/sig1/off0.1/next_open/exp20` | 0.1982 | passes (b),(c) | 4 | 0 / 89 | -0.40*, -0.10*, -0.17*, -0.37* | 3/5 | 108 |
| F Bull flag proxy (D-005) | 243 | exc_60d | #466 `L10/g20/r25/d20/vNone` | 0.0295 | `isolated peak` | 7 | 0 / 10 | -0.09*, 0.16*, 0.08*, -0.18* | 2/5 | - |
| S ATR stop (D-008) | 45 | expectancy_r | #596 `atr15x6/wilder` | 0.2511 | `isolated peak` | 0 | 0 / 0 | -0.27*, 0.56, 0.67, 0.46 | 2/5 | 27 |
| X Exit hierarchy (D-009) | 35 | expectancy_r | #622 `m3/donch2` | 0.3521 | `isolated peak` | 0 | 0 / 0 | -0.38*, 0.48, 0.41, 0.21* | 0/5 | 25 |
| R Risk / add-on (D-010, D-011) | 90 | cagr_over_maxdd | #670 `leg0.5/camp2.0/port10.0/day4.0/target` | 0.0986 | passes (b),(c) | 6 | 0 / 0 | 0.20*, -0.03*, 0.59, -0.14* | 3/5 | 90 |
| G Regime (D-012) | 14 | cagr_over_maxdd | #748 `breadth60/pyhl0` | 0.1075 | `isolated peak` | 1 | 0 / 0 | 0.53, 0.16*, 0.13*, -0.57* | 4/5 | 14 |

`*` = flagged `unstable`. Plateau-passing = meets (a), (b) and (c) of §5.3 (an evidence label; the protocol offers plateau neighbours, not isolated peaks, to the PO). A block 'best' flagged `isolated peak` is not offered as a candidate. Event blocks have a 95 % interval (bootstrap by instrument, seed 20261130); blocks C, S, X use a by-instrument bootstrap of mean R; blocks R and G have none.

## 5. Integrity checks (§6.1)

| check | result |
|---|---|
| No future bar access: re-run on data truncated at 5 cut dates (2003-09-30, 2008-12-31, 2012-06-28, 2012-06-29, 2016-03-31) gives the same eligibility, checklist, signals, flag breaks, ATR, SMA50, Donchian low, regime gate, Monthly breakout events and first-leg entries | PASS |
| No same-close fill (every entry bar after the decision bar, fill inside the entry bar's range, never the prior close; 586 reference trades) | PASS |
| SMA(20/50/200) is NaN before N valid bars and whenever its window holds an unknown bar (real snapshot) | PASS |
| Reproducibility: reference run twice in a fresh process, output hashes `7e94ca28...82e5c` and `7e94ca28...82e5c` | PASS; also equals the cold benchmark hash and run #755 |
| One adjustment mode per run, mixed inputs refuse to run (unit test) | PASS (68 tests) |
| Hold-out not opened: panel end 2017-12-29; loading past 2017-12-31 raises `PermissionError` | PASS |
| Hash of the frozen snapshot verified at every engine start | PASS |

Raw record: `integrity.json`.

## 6. Anomalies, limitations, open points

1. **Truncation harness false alarm (fixed, disclosed).** The first run of the truncation check failed at cut 2012-06-29. Cause: that day is the last session of June 2012 but June ends on Saturday 06-30, so the truncated panel correctly treats the June Monthly bar as incomplete while the check compared against full-panel events dated 06-29 (23 events, all at that bar; no event existed only in the truncated run). It is a comparison artefact, not look-ahead. The check now counts a Monthly bar as known only when its calendar period ended on/before the cut (as `resample` does). Cuts 06-28 and 06-29 both pass.
2. **Concentration.** Every portfolio run in blocks C, R and G, and most in S and X, has > 50 % of net P&L from 5 instruments; this is partly a denominator effect (small total net P&L, reference net CAGR 2.00 %). Reported, not corrected.
3. **Thin folds.** Daily blocks have 2-year folds; many trade configurations have < 30 trades in some fold (`insufficient sample`), which by rule cannot pass (c). The counts are in the block summary table.
4. **Plateau definition on one-at-a-time designs.** Neighbours exist only where the design contains them; optional filters (`off`) count as the lowest grid step of their parameter. Configurations without neighbours are `n/a` for (b). Preset grids (S, X) are chains of presets, so neighbours are few.
5. **Not implemented / not run:** deflated-Sharpe adjustment; heat maps for every pair in full factorial form (tables are slices through the reference; one-at-a-time designs leave cells blank); portfolio bootstrap intervals for blocks R and G; top-1 / top-5 removal is trade-level, not a re-simulation; shortlist re-runs and hold-out (need a PO shortlist).
6. **`revised` bar count is very high.** The quality report counts 5,043,362 of 7,151,004 bars as `revised` (differing between the two fetches, exact-equality comparison). It is counted separately from the `valid` / non-valid classes (7,130,950 valid) and did not exclude instruments. Consistent with retroactive provider adjustment between the two fetch days; the cause was not investigated here. It is a data-quality caveat for any reading of the results.
7. **Free-data caveats** (D-017): survivorship bias, provider-adjusted history, 9 instruments excluded by the > 1 % non-valid-bar rule (see the data-quality report in the manifests). No mock or synthetic data entered any result.

## 7. Files

- `run_index.csv`: run number, run id, block, label, adjustment mode, cost multiplier, output hash.
- `manifests/<block>.jsonl`: the full §6.2 manifest of every run (parameter set, snapshot id and hash, protocol version and PO approval reference, cost model, code version, environment, seed, data quality, label).
- `blocks/<block>.md`: per-configuration evidence, walk-forward, instability and heat maps.
- `summary.json`, `integrity.json`: machine-readable summaries. Raw data, snapshots and per-run trades stay in the gitignored `research/data` and `research/runs`.

Reproduce (from `research/`): `uv sync`; `uv run python -m apexres.cli batch --snapshot snap-20261201-aaa4b532`; `... integrity --snapshot ... --out ...`; `... report --snapshot ... --out ../docs/parameter-research/results` (needs the frozen snapshot, which is not committed).
