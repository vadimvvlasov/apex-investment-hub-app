# A0.6c evidence report: loss attribution and price-derived stock quality (protocol pr-0.4)

> **RESEARCH — optimistic, survivorship-biased; not product data.** U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date.

Evidence only. This report recommends no default, accepts no threshold, changes no M-xxx / D-xxx status and proves no edge (`00` §0.1, §12.2). Development period 2000-01..2017-12 only; the 2018+ hold-out was **not opened** (not loaded; guard test and integrity check below).

**Forking-path disclosure (pr-0.4 §3.4, text unchanged):** The reference configuration and this analysis follow from earlier results (#9) that were already known. The hypotheses H1-H6 were fixed before any run of this analysis and were not tuned on any result of it. The number of tests is disclosed: 6 hypotheses, 12 primary tests, and the strategy runs listed in pr-0.4 §6. The universe consists of current index constituents, so the results are survivor-biased and are optimistic; they are an upper bound, not an estimate of live performance.

**Counts:** hypotheses = 6, primary tests = 12, strategy runs = 221 (cap 221), random-subset draws = 100 + 100. Every result below belongs to this set.

## 1. What was run

- Protocol `pr-0.4` (rev. 2a), approved by the PO: https://github.com/vadimvvlasov/apex-investment-hub-app/issues/20#issuecomment-7302757853.
- Snapshot `snap-20261201-aaa4b532` (sha256 re-verified at every engine start, no re-fetch). Sandbox code commit `9d72ced1a0c4fc52822076960069d07b4bc6a161`, `dirty` = ['False'].
- **Reference reproduction: PASS.** Output hash `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c` equals the #9 hash `7e94ca28...82e5c`; A-repeat hash equal; all six filtered repeats equal their runs.
- **Run accounting (disclosure).** 221 strategy runs in the final clean-tree batch (1 A-ref + 1 A-repeat + 1 A-gross + 6 + 6 + 6 filtered/repeat/2x-cost + 100 + 100 random). Outside that count: one cold reference run through the existing `bench` command before the driver existed (same hash; it was the hash-reproduction pre-check), one dirty-tree driver run of A-ref (discarded after the code was committed; same hash), and the integrity re-computations (feature re-runs on truncated panels, not strategy runs). No new configuration was evaluated outside pr-0.4 §6; the PO accepted these two extra executions of the same reference configuration as not a breach of the 221 cap (decision on the QA verdict, issue #20).

## 2. Part A: loss attribution of the reference run (no hypotheses)

### A1 Signal funnel

| stage | count |
|---|---|
| instrument-months in development period (U0 with a month-end bar) | 146115 |
| ... eligible point-in-time (history, ADV, close > SMA200) | 44517 |
| ... and Phase 1 proxy passed | 24185 |
| ... and Phase 2 base proxy passed | 15714 |
| Phase 3 breakout events (Monthly, all stages 1-3 passed) | 2249 |
| events with an entry candidate (daily checklist M-007/M-008 + 20-day breakout + stop-order fill within expiry) | 1528 |
| accepted by portfolio risk/cash rules (filled legs) | 586 |
| skipped by risk caps | 3 |
| skipped by cash | 939 |

P&L exists only for filled trades. Of 1,528 entry candidates only 586 were filled: 939 were skipped because no cash was free (the strategy is on average 64.5 % invested, 16 positions at the peak) and 3 by risk caps. Which candidates get a slot is therefore decided by the order of arrival, not by quality.

Exit types (exit model 1 with close-based trigger: only 'close below stop' and 'end of data' can occur; zero cells are shown as `insufficient sample`, not as zero):

| exit_type | trades | net_pnl | expectancy_r | win_rate | median_hold_days |
|---|---|---|---|---|---|
| stop (intraday) | 0 | 0 | insufficient sample | insufficient sample | insufficient sample |
| close below stop (next open) | 576 | 1.621e+05 | 0.05473634960446088 | 0.3802083333333333 | 36.0 |
| SMA50 breach | 0 | 0 | insufficient sample | insufficient sample | insufficient sample |
| Donchian | 0 | 0 | insufficient sample | insufficient sample | insufficient sample |
| end of data | 10 | 2.643e+05 | insufficient sample | insufficient sample | insufficient sample |
| all | 586 | 4.264e+05 | 0.09768816600610468 | 0.3873720136518771 | 36.0 |

Ten positions still open at the end of the data (2017-12-29) are marked to the last close and carry about 264 k of the 426 k net P&L (62 %).

### A2 Gross vs net

Same 586 trades: gross P&L 649,629, net 426,398; costs 223,231 (34 % of gross P&L), exact decomposition from logged per-trade fields (residual 8.7e-11):

| cost item | amount | share of costs |
|---|---|---|
| commission (both sides) | 56,165 | 25.2 % |
| half-spread (both sides) | 56,165 | 25.2 % |
| entry slippage | 55,840 | 25.0 % |
| stop slippage | 55,062 | 24.7 % |

Net CAGR 2.00 %; zero-cost re-run (A-gross: cost multiplier 0, a separate run that sizes and selects slightly differently; it is not a replay of the 586 reference trades, whose own gross P&L is smaller): CAGR 3.41 %, 587 trades, max drawdown -33.46 %. Costs cut about 1.4 percentage points of CAGR; they do not explain the gap to the benchmarks (S&P 500 TR 5.41 %, equal-weight U0 18.09 %).

### A3 By year and by regime (regime diagnostic only)

| year | strategy_net_return | sp500_tr_return | ew_u0_return | trades_entered | net_pnl_entered | expectancy_r | win_rate |
|---|---|---|---|---|---|---|---|
| 2000 | 0.07167 | -0.09104 | 0.2596 | 10 | 1145 | insufficient sample | insufficient sample |
| 2001 | -0.09053 | -0.1189 | 0.2126 | 13 | -4.581e+04 | insufficient sample | insufficient sample |
| 2002 | -0.08665 | -0.221 | -0.04552 | 16 | -6.514e+04 | insufficient sample | insufficient sample |
| 2003 | 0.04545 | 0.2868 | 0.5568 | 28 | 3.161e+04 | insufficient sample | insufficient sample |
| 2004 | -0.01875 | 0.1088 | 0.2665 | 38 | -4733 | 0.01117022538547805 | 0.3157894736842105 |
| 2005 | 0.05634 | 0.04912 | 0.1366 | 38 | 5.474e+04 | 0.23551662058466832 | 0.5 |
| 2006 | 0.118 | 0.1579 | 0.2339 | 27 | 9.311e+04 | insufficient sample | insufficient sample |
| 2007 | -0.1835 | 0.05494 | 0.08473 | 46 | -2.213e+05 | -0.5788723396692274 | 0.17391304347826086 |
| 2008 | -0.1719 | -0.37 | -0.3173 | 21 | -1.144e+05 | insufficient sample | insufficient sample |
| 2009 | 0.0293 | 0.2646 | 0.5312 | 16 | 1.889e+04 | insufficient sample | insufficient sample |
| 2010 | 0.03457 | 0.1506 | 0.2935 | 36 | 5.89e+04 | 0.2880588480574139 | 0.6111111111111112 |
| 2011 | 0.01014 | 0.02112 | 0.0334 | 40 | -1.485e+04 | -0.18171117844782653 | 0.375 |
| 2012 | 0.1057 | 0.16 | 0.2322 | 37 | 1.683e+05 | 0.8969234375931455 | 0.5405405405405406 |
| 2013 | 0.2497 | 0.3239 | 0.4186 | 40 | 1.536e+05 | 0.37779507220538766 | 0.45 |
| 2014 | 0.1332 | 0.1369 | 0.1641 | 44 | 1.415e+05 | 0.26420345282277224 | 0.45454545454545453 |
| 2015 | -0.1145 | 0.01384 | 0.02081 | 45 | -2.052e+05 | -0.34896366406816504 | 0.24444444444444444 |
| 2016 | 0.02843 | 0.1196 | 0.2368 | 47 | 1.011e+05 | 0.31440044886094765 | 0.44680851063829785 |
| 2017 | 0.2754 | 0.2183 | 0.2641 | 44 | 2.749e+05 | 0.4993550463365502 | 0.4090909090909091 |

| regime_at_entry | trades | net_pnl | expectancy_r | win_rate | median_trade_return_pct |
|---|---|---|---|---|---|
| bull (S&P 500 close > weekly SMA200), diagnostic | 471 | 4.366e+05 | 0.1198 | 0.38 | -2.346 |
| not bull, diagnostic | 115 | -1.016e+04 | 0.007245 | 0.4174 | -2.659 |

Years with < 30 trades show `insufficient sample` for expectancy and win rate. The strategy lost money in 2001, 2002, 2004, 2007, 2008, 2015 and trailed S&P 500 TR in most up years.

### A4 Concentration

Top-1 instrument BA = 25.0 % of net P&L; top-5 (BA, LUV, XOM, KR, STZ) = 84.5 % (`concentrated`, > 50 %); top 10 % of trades (59) = 371 % of net P&L (the remaining trades lose in total). Expectancy R without top-1 / top-5 instruments: 0.0827 / 0.0303. Instruments traded: 263.

### A5 MFE vs realised

| group | trades | mean_mfe_r | mean_realised_r | median_mfe_r | median_realised_r | mean_mfe_pct | mean_realised_pct | share_of_mfe_given_back |
|---|---|---|---|---|---|---|---|---|
| all trades | 586 | 1.357 | 0.09769 | 0.8307 | -0.3593 | 9.642 | 0.5647 | 0.928 |
| winners (net P&L > 0) | 227 | 2.68 | 1.375 | 2.155 | 0.8373 | 18.97 | 9.633 | 0.4869 |
| losers (net P&L <= 0) | 359 | 0.5195 | -0.7102 | 0.4308 | -0.6868 | 3.742 | -5.169 | 2.367 |

The average trade reached +1.36 R at its best and finished at +0.10 R (about 93 % of the maximum favourable excursion is given back; descriptive ratio, no threshold). Losers carry a median MFE of 0.43 R before being stopped out.

### A6 Exposure

Share of days with an open position 90.4 %; mean share of capital invested 64.5 %; concurrent positions mean 6.2, max 16; mean / max open risk (heat) 1.46 % / 6.14 %.

### A7 Tie-out to the #9 report

| item | #9 report | this run | match |
|---|---|---|---|
| trades | 586 | 586 | True |
| net CAGR % | 2 | 2 | True |
| gross CAGR % (zero-cost re-run A-gross 587 trades) | 3.41 | 3.41 | True |
| top-5 share of net P&L % | 84.5 | 84.5 | True |

All four figures tie out exactly (it is the same run, same hash).

### §2a Worst index months (descriptive; not a hypothesis, not in the 12 tests)

Worst 10 % = 22 months (**always `insufficient sample`**, as clarified in pr-0.4 rev. 2a); worst 20 % = 43 months. Full tables with index, equal-weight U0, median stock, share of scored stocks with a negative return, reference-strategy return and the equal-weight return of each selected set: `A_worst_10pct_months.csv`, `A_worst_20pct_months.csv`, all months `A_months_all.csv`. Months in which no stock was scored (n_scored = 0) show empty cells in the selected-set columns (`ew_selected_H1`..`H6`); this applies to three of the four worst-10 % months quoted below (2008-01, 2008-06, 2015-08). In the worst 10 % months the reference strategy lost 5.5 % in 2008-01, 5.4 % in 2008-06, 4.9 % in 2008-09 and 7.6 % in 2015-08 and was close to flat in several 2001-2002 and 2008-2009 months (it was out of the market).

## 3. Part B: price-derived stock quality (pre-registered H1-H6)

### 3.1 Instrument availability and a consequence of the approved scoring rule

Per decision date (216 month-ends, `B_availability_per_decision_date.csv`): number of U0 instruments with data, eligible, scored, unknown (with reason). Scored instruments range from 10 (smallest non-zero month) to 348; in January 2000 only 68 instruments are scored (10-year history, liquidity and trend eligibility on a survivor list). **64 of 216 decision months have zero scored instruments** because the S&P 500 TR had fewer than 12 down months in the trailing 36 (pr-0.4 §3.1 minimum-down-months rule; the blocked months are 2005-07, 2005-09, **2005-12..2008-01 (26 months in a row, the longest block)**, 2008-04, 2008-05, 2012-02, 2012-03, 2013-05..2013-12, 2014-05..2015-08, 2015-10, 2015-11 and 2017-07..2017-12). By the approved rule these instruments are `unknown`, excluded and never passed. Consequence: **every filtered and random-subset strategy run is blocked from new entries in those months** (about 30 % of the development period), the 10-year-history eligibility already thins the early years, and the unfiltered reference (A-ref) is not blocked. This is the protocol working as written, not an implementation choice; 64 of 216 months (29.6 %) are blocked, so the filtered runs are **not like-for-like with A-ref**: the filtered-vs-A-ref CAGR comparison is not a clean test of the filter (the random controls share the blocking and are the fair comparison). A re-run would need a revised, pre-registered 'market decline' definition in a new protocol before any run (PO decision: no pr-0.5 now).

### 3.2 Event study: selected tercile vs rest (O1, O2), 12 primary tests

O1 = median forward 12-month excess return vs S&P 500 TR, selected minus rest (hypothesis: > 0). O2 = pooled forward downside capture, selected minus rest (hypothesis: < 0). p-values: one-sided instrument-clustered bootstrap (2000 resamples, seed 20261201, percentile tail probability, floor 1/2001); adjusted over all 12 p-values.

| hypothesis | outcome | estimate | ci95_low | ci95_high | p_raw | p_BH | p_BY | p_Bonferroni |
|---|---|---|---|---|---|---|---|---|
| H1 | O1 | 0.0101 | -0.0041 | 0.0231 | 0.0880 | 0.1759 | 0.5459 | 1.0000 |
| H1 | O2 | 0.0287 | -0.0595 | 0.1177 | 0.7281 | 0.9265 | 1.0000 | 1.0000 |
| H2 | O1 | -0.0163 | -0.0296 | -0.0025 | 0.9900 | 0.9900 | 1.0000 | 1.0000 |
| H2 | O2 | -0.4828 | -0.5793 | -0.3870 | 0.0005 | 0.0012 | 0.0037 | 0.0060 |
| H3 | O1 | -0.0058 | -0.0203 | 0.0102 | 0.7721 | 0.9265 | 1.0000 | 1.0000 |
| H3 | O2 | -0.5371 | -0.6298 | -0.4455 | 0.0005 | 0.0012 | 0.0037 | 0.0060 |
| H4 | O1 | 0.0002 | -0.0145 | 0.0139 | 0.4953 | 0.7429 | 1.0000 | 1.0000 |
| H4 | O2 | -0.5680 | -0.6701 | -0.4700 | 0.0005 | 0.0012 | 0.0037 | 0.0060 |
| H5 | O1 | -0.0166 | -0.0299 | -0.0012 | 0.9825 | 0.9900 | 1.0000 | 1.0000 |
| H5 | O2 | -0.6673 | -0.7729 | -0.5708 | 0.0005 | 0.0012 | 0.0037 | 0.0060 |
| H6 | O1 | 0.0005 | -0.0150 | 0.0156 | 0.4898 | 0.7429 | 1.0000 | 1.0000 |
| H6 | O2 | -0.2206 | -0.3274 | -0.1066 | 0.0005 | 0.0012 | 0.0037 | 0.0060 |

### 3.3 Verdicts (pre-registered rule, pr-0.4 §3.3 a-e)

| H | selected n / rest n pairs | median excess sel / rest | O1 | O2 | (a) BH | (a) BY + Bonf. | (b) O2 dir. | (c) folds O1>0 | (d) > random p95 | (e) not conc. and CI > 0 | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 9091 / 18027 | 3.66 % / 2.65 % | 1.01 % | 0.029 | False | False | False | 2/3 | True | False | **not supported** |
| H2 | 9091 / 18027 | 1.99 % / 3.62 % | -1.63 % | -0.483 | False | False | True | 0/3 | False | False | **not supported** |
| H3 | 9091 / 18027 | 2.63 % / 3.21 % | -0.58 % | -0.537 | False | False | True | 0/3 | False | False | **not supported** |
| H4 | 9091 / 18027 | 3.02 % / 3.00 % | 0.02 % | -0.568 | False | False | True | 1/3 | False | False | **not supported** |
| H5 | 9091 / 18027 | 2.03 % / 3.69 % | -1.66 % | -0.667 | False | False | True | 0/3 | False | False | **not supported** |
| H6 | 4881 / 22237 | 3.05 % / 3.01 % | 0.05 % | -0.221 | False | False | True | 2/3 | False | False | **not supported** |

**No hypothesis is supported.** H1 (relative strength) has the right sign (O1 +1.0 percentage point) but its BH-adjusted p is 0.18 and its bootstrap interval includes zero. H2, H3 and H5 (low downside capture, low downside beta, low volatility) have the opposite sign: the selected group earned 0.6 to 1.7 points less excess return than the rest (for H2 and H5 the interval excludes zero), in line with the sign caveat on Ang et al. in pr-0.4 §1 and with the low-volatility confound. H4 and H6 are indistinguishable from zero. O2 is strongly negative for H2-H6 (selected stocks capture less of index declines in the following year), significant under all three corrections, but that is persistence of the measured behaviour, it is not paid for in excess return, and O2 alone cannot give a verdict. H5 (plain volatility) behaves like H2-H4 on O2, so the downside measures add no visible information beyond low volatility on this outcome (descriptive read, no test defined).

Random-subset control for O1 (100 draws, selected-minus-rest median, mean about 0.0): the selected O1 exceeds the 95th percentile only for H1 (0.0101 vs 0.0053), which still fails (a) and (e). Event-level concentration: top-5 instruments hold 20-40 % of the selected group's excess-return sum (none `concentrated`); condition (e) nevertheless fails for all six because the lower bound of the bootstrap interval of O1 is not above zero.

Folds (O1 sign by 4-year decision-date block, `B_folds.csv`): H1 -5.7 / +1.7 / +3.5 points (2 of 3); H2, H3, H5 negative in all three; H4 mixed; H6 -5.0 / +1.3 / +0.7. By decision year: `B_by_decision_year.csv`. Sensitivity of O1 / O2 to other fractions (quartile, half; no new hypotheses, no verdict): `B_sensitivity_fractions.csv`; the signs of O1 are the same as for terciles in every case except H1 O2 (sign flips between quartile and half) and H4 O1 (about zero).

### 3.4 Strategy-level comparison (descriptive, not a hypothesis test)

Dev period, net of `cm-0.1`. Unfiltered reference vs the strategy restricted to the selected set, with the random-subset control (100 runs of the same size) and both benchmarks (S&P 500 TR 5.41 % CAGR / -55.25 % drawdown; equal-weight U0 18.09 % / -53.56 %). Number of hypotheses 6, strategy runs 221 next to every figure.

| run | trades | net CAGR | gross CAGR | max DD | Sharpe | expectancy R | top-5 share | `concentrated` | net CAGR at 2x costs | `cost-sensitive` (CAGR / exp.) | net CAGR above share of random runs | DSR (N=7) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-ref | 586 | 2.00 % | 3.41 % | -36.1 % | 0.26 | 0.098 | 84 % | True | n/a | n/a / n/a | n/a | 0.60 |
| H1 | 300 | 2.90 % | 3.70 % | -18.0 % | 0.44 | 0.279 | 64 % | True | 2.12 % | True / True | 73 % | 0.85 |
| H2 | 297 | 2.84 % | 3.68 % | -18.3 % | 0.42 | 0.251 | 62 % | True | 2.03 % | True / False | 72 % | 0.82 |
| H3 | 290 | 4.80 % | 5.62 % | -14.0 % | 0.69 | 0.399 | 31 % | False | 3.96 % | False / True | 99 % | 0.98 |
| H4 | 327 | 2.27 % | 3.19 % | -20.1 % | 0.35 | 0.257 | 63 % | True | 1.38 % | True / True | 38 % | 0.73 |
| H5 | 310 | 2.18 % | 3.05 % | -22.7 % | 0.34 | 0.197 | 65 % | True | 1.30 % | True / True | 36 % | 0.72 |
| H6 | 230 | 3.33 % | 4.00 % | -17.5 % | 0.55 | 0.357 | 54 % | True | 2.68 % | False / False | 73 % | 0.93 |

Random-subset control, 100 strategy runs each (tercile size / H6 size): net CAGR mean 2.46 % / 2.78 %, p5-p95 1.03 % to 3.97 % / 1.28 % to 4.16 %; expectancy R mean 0.230 / 0.255; max drawdown mean -20.1 % / -16.3 %.

Reading: random thirds of the same scored cross-section already earn about 2.5 % (above the unfiltered 2.0 %) with a smaller drawdown, so most of the improvement of the filtered strategies over A-ref is produced by the filter mechanics (blocked months, fewer candidates competing for cash), not by the characteristic. Within the random band: H1, H2, H4, H5, H6. Above the random 95th percentile on net CAGR, expectancy and CAGR / max drawdown: **H3 only** (4.80 % net CAGR, 0.40 R, drawdown -14 %, top-5 share 31 %, not `concentrated`), whose event-level O1 is negative (-0.6 points) and which is one of six strategies compared; with 6 strategies and 3 metrics a 95th-percentile exceedance is not unexpected, and the strategy result does not enter the verdicts. Cost sensitivity: net CAGR is `cost-sensitive` (changes by more than 20 % at 2x costs) for H1, H2, H4, H5; not for H3, H6. All six filtered strategies remain below both benchmarks in CAGR. Deflated Sharpe (N_trials = 7, dispersion estimated from these 7 runs only): A-ref 0.60, H1 0.85, H2 0.82, H3 0.98, H4 0.73, H5 0.72, H6 0.93. By year and by regime for every strategy: `B_strategy_by_year.csv`, `B_strategy_by_regime.csv`. Plateau / `isolated peak` / `unstable` flags do not apply: no parameter is tuned or fitted (pr-0.4 §3.2).

## 4. Survivorship and controls

All results are optimistic and survivorship-biased: U0 is today's S&P 500 + S&P 400 membership, so 2000-2017 'quality' is partly selected by survival and index membership (look-ahead via the constituent list; Daniel et al., arXiv:0810.1922, reports index-membership look-ahead of up to about 8 % per year for the S&P 500). Control 1 is equal-weight buy-and-hold of U0 (18.09 % CAGR, shares the bias). Control 2 is the random same-size subset (above). A selected group that beats the rest but not the random control carries 'no evidence beyond the universe's own bias'. No correction is applied; no magnitude is inferred. On a survivorship-free universe (#16) H1-H6 would be re-run unchanged; a result that disappears there is attributed to survivorship / membership look-ahead.

## 5. Integrity checks (pr-0.4 §4)

| check | result |
|---|---|
| Reference hash reproduced (`7e94ca28...82e5c`), A-repeat equal, 6 filtered repeats equal | PASS |
| Truncation re-run for C1-C5, scored set and H1-H6 selection (20 seeded decision dates, 50 seeded instruments reported; every instrument and every earlier date compared) | PASS |
| Forward-window leakage unit test (same past, different future gives identical scores) | PASS (pytest) |
| No same-close fill, adjustment mode, filter respected (each filtered trade's instrument was selected at the latest month-end before its signal bar), hold-out field, `pr-0.4` in 14 checked run manifests (A-ref, A-gross, 6 filtered, 6 at 2x costs) | PASS |
| Completed bars only (last Monthly bar 2017-12-29) | PASS |
| Hold-out not opened: panel end 2017-12-29; ok: loading past 2017-12-31 raises PermissionError; guard unit test; the new code never passes the hold-out opening argument (source scan test) | PASS |
| One adjustment mode per run (`split+dividend`); manifests carry `protocol_version = pr-0.4`, approval URL, hypothesis id, `W`, selection rule, bootstrap and control seeds, `RESEARCH` label | PASS |
| Scope: code only under `research/**`; no import from or to production code (unit test) | PASS |

Raw record: `integrity.json`.

## 6. Interpretations, limitations and open points (none changes a pr-0.4 number)

1. **Minimum-down-months rule blocks 64 of 216 months** (section 3.1). Longest block 2005-12..2008-01 (26 months). Pre-registered, executed as written; the filtered runs are not like-for-like with A-ref. PO decision: no pr-0.5 now. If the quality selection is re-run later (e.g. on the #16 universe), the 'market decline' definition must be revised and pre-registered in a new protocol before any run. No run outside pr-0.4 was made.
2. **Event-level `concentrated` (pr-0.4 §3.3 e) is not defined for event studies.** Applied the §5.4 rule to the selected group's summed excess return (top-5 instruments > 50 %). The strategy-run `concentrated` flag is shown separately and was not used for the verdict. Verdicts would be 'not supported' for every hypothesis under either reading, because (a) fails for all six.
3. **Selected-set size** = ceil(n/3) of scored instruments per date; ties by instrument index.
4. **Benchmark base.** `^SP500TR` in the snapshot is close-only (open = high = low = close). Forward excess = stock (open of the first bar after the decision month-end to close at the end of month +12) minus TR (close at the decision date to close at month +12). The first forward month of O2 uses the stock's first open; index months are close to close.
5. **p-values** are one-sided percentile-bootstrap tail probabilities with one shared set of 2000 instrument resamples for all tests; overlapping forward windows and market-wide time clustering are not removed (stated limitation, pr-0.4 §3.4). The p floor is 1/2001.
6. **Shared controls.** H1-H5 share the 100 tercile-size random draws; H6 uses its own 100. The same draws drive the event control and the strategy runs.
7. **Exits.** Only close-below-stop and end-of-data exits occur in the reference; 10 end-of-data positions carry 62 % of net P&L.
8. **Reference at 2x costs** was not re-run here (block K of #9: 0.64 % net CAGR).
9. **Quality evidence is price-derived only** (D-014 `no`); no fundamentals.
10. Run accounting disclosure in section 1 (two extra executions of the same reference configuration outside the 221; accepted by the PO).
11. **Post-run code changes (QA round, no effect on results).** `report.py`, `attribution.py` (one label string) and `integrity.py` (the hold-out guard probe now calls `load_panel` on a non-existent snapshot path, so it cannot read hold-out data even if the guard regressed) changed after the run commit; the CSV notice line and wording fixes were applied to the result files. No run, number, verdict or hash changed; `bench` re-run on the reference reproduces `7e94ca28...82e5c`, and the integrity checks were re-run (all PASS).

## 7. Citation verification (PO answer 9)

- Benjamini, Hochberg (1995), J. Royal Statistical Society B 57(1), 289-300: the title is **'Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing'** (confirmed from several bibliographic records on 2026-12-01; Benjamini's 2010 retrospective cites an informal variant 'a new and powerful approach to multiple comparisons', which is not the published title). Primary text not read.
- Ang, Chen, Xing, 'Downside Risk', Review of Financial Studies **19(4)**, 1191-1239 (2006): confirmed on the NBER page (w11824) on 2026-12-01.
- The '~1.4 %/yr' survivorship figure (Elton, Gruber, Blake 1996, RFS 9(4), 1097-1120): **not verified** (the abstract and records seen give no annual figure); stays dropped and is not cited.

## 8. Files

Every result CSV starts with a one-line comment (`# RESEARCH - optimistic, survivorship-biased ...`); skip it when reading (`pandas.read_csv(path, skiprows=1)`). No manifest or hash covers the CSV files (manifests hash run outputs, not these tables). `analysis.json` (all numbers), `A_*.csv` (Part A and worst-month tables), `B_*.csv` (tests, folds, years, sensitivity fractions, availability, strategies), `integrity.json`, `run_index.csv`, `manifests.jsonl` (full §6.2 manifest of all 221 runs). Raw data, snapshots, per-run trades and equity stay in the gitignored `research/data` and `research/runs`.

Reproduce (from `research/`): `uv sync`; `uv run python -m apexres.a06c.cli run`; `... integrity --out ...`; `... analyse --out ...`; `... report --out ...` (needs the frozen snapshot, not committed).
