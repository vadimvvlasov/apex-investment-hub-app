# A0.6f evidence report: exit losses and cash-skip attribution (protocol pr-0.5)

> **RESEARCH — optimistic, survivorship-biased; not product data.** U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date.

Evidence only. This report recommends no default, accepts no threshold, changes no M-xxx / D-xxx status, adopts no exit, ordering or sizing rule and proves no edge (`00` §0.1, §12.2). Development period 2000-01..2017-12 only; the 2018+ hold-out was **not opened** (not loaded; guard test and integrity check below). Counterfactual outcomes are labelled counterfactual and are never realised results; oracle orderings are labelled **oracle, not a rule**.

**Forking-path disclosure (pr-0.5 §3.4, text unchanged):** The reference configuration and this analysis follow from earlier results that were already known: the #9 block X (exit hierarchy) and block R results, and the #20 Part A figures (about 93 % of MFE given back, 10 end-of-data positions carrying 62 % of net P&L, 939 of 1,528 candidates skipped for lack of cash) were seen before the hypotheses H-F1..H-F7 were written. In #9 the Donchian-20, 2-break exit was the best-ranked block X configuration by expectancy and was flagged as an isolated peak; the variants fixed in this protocol follow the `pr-0.3` §3.12 selection rule applied to the grid, but they are not independent of results already seen. The hypotheses were fixed before any run of this analysis and were not tuned on any result of it. The number of tests is disclosed: 7 hypotheses, 14 primary tests, and the strategy runs listed in pr-0.5 §6. The universe consists of current index constituents, so the results are survivor-biased and optimistic; they are an upper bound, not an estimate of live performance.

**Counts:** hypotheses = 7, primary tests = 14, strategy runs = 125 (cap 125; 6 of them reused-by-hash verification runs, 119 new), random-order draws = 100. Every result below belongs to this set.

## 1. What was run

- Protocol `pr-0.5` (`protocol-pr-0.5.md`), approved by the PO as drafted: https://github.com/vadimvvlasov/apex-investment-hub-app/issues/23#issuecomment-7304098951 (cited in every manifest, field `po_approval_ref`).
- Snapshot `snap-20261201-aaa4b532` (sha256 re-verified at every engine start, no re-fetch). Run batch executed on commit `e36978ae6bb45b8bac369c5e4e9fa39f8defbdcf`, `dirty` = ['False'].
- The run batch is the committed code named above; the analysis, integrity and report modules were finalised in later commits (no change to run behaviour; reference and reused hashes were checked inside the batch).
- **Reference reproduction: PASS.** R-ref output hash `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c` equals the #9 hash. All 5 other reused #9 runs (619, 622, 633, 645, 754) re-executed and equal their recorded hashes: True. All 6 repeats (3 orderings, relaxed cash, 2 oracle) equal their runs: True.
- **Tie-out to #20 Part A: PASS on all 8 items** (table below).

| item | #20 Part A | this run (R-ref) | match |
|---|---|---|---|
| filled trades | 586 | 586 | True |
| entry candidates | 1528 | 1528 | True |
| skipped for cash | 939 | 939 | True |
| skipped by risk caps | 3 | 3 | True |
| share of MFE given back (about 93 %) | 93 | 93 | True |
| end-of-data positions | 10 | 10 | True |
| end-of-data share of net P&L (62 %) | 62 | 62 | True |
| top-5 instruments share of net P&L % (84.5) | 84.5 | 84.5 | True |

- Run accounting: 125 runs = 6 reused (verification) + 4 exit alternatives at 2x costs + 3 orderings at 1x + 3 repeats + 3 at 2x + 100 random-order draws + 3 descriptive + 3 repeats. No run outside the cap was made (the harness runs each configuration once; the 6 repeated pairs are inside the budget). Integrity re-computations (ordering-key re-runs on truncated panels) are not strategy runs.
- Engine change: the portfolio replay additionally returns a per-candidate status and accepts a `no cash` switch; ordering hooks are inactive by default. The reference hash is unchanged by these edits (verified). No default, rule or threshold was changed.

## 2. Descriptive tables (no hypothesis; not in the multiple-testing count)

All figures are the reference run (R-ref), development period. `insufficient sample` = fewer than 30 trades (never zero).

### E1 MFE / MAE capture by exit type

| exit_type | trades | mean_mfe_r | mean_mae_r | mean_mfe_pct | mean_mae_pct | mean_realised_r | median_realised_r | share_of_mfe_given_back | note |
|---|---|---|---|---|---|---|---|---|---|
| close below stop (next open) | 576 | 1.326 | 0.6359 | 9.49 | 4.597 | 0.05474 | -0.3706 | 0.9587 |  |
| end of data | 10 |  |  |  |  |  |  |  | insufficient sample |
| all trades | 586 | 1.357 | 0.6317 | 9.642 | 4.564 | 0.09769 | -0.3593 | 0.928 |  |

Only two exit types occur (576 close-below-stop, 10 end-of-data). About 93 % of the favourable excursion is given back on average (95.9 % on the 576 stop exits).

### E2 Stop distance vs realised loss (quartiles of the 586 trades)

| stop_distance_quartile | range_pct_of_fill | trades | median_stop_distance_pct | mean_realised_r | mean_r_of_losers | n_losers | share_exits_fill_below_stop | mean_stop_slippage_r |
|---|---|---|---|---|---|---|---|---|
| Q1 | 3.04-5.72 | 147 | 5.023 | 0.2324 | -0.7471 | 94 | 0.8125 | 0.1896 |
| Q2 | 5.72-6.98 | 146 | 6.324 | 0.04083 | -0.7389 | 91 | 0.8322 | 0.1903 |
| Q3 | 6.98-8.49 | 146 | 7.612 | 0.1076 | -0.7357 | 89 | 0.7552 | 0.2055 |
| Q4 | 8.49-21.41 | 147 | 10.16 | 0.009574 | -0.612 | 85 | 0.8356 | 0.1133 |

### E3 Holding-period profile

| holding_days | trades | net_pnl | expectancy_r | note |
|---|---|---|---|---|
| <= 10 | 45 | -3.401e+05 | -1.09 |  |
| 11-20 | 100 | -5.414e+05 | -0.8619 |  |
| 21-40 | 175 | -6.216e+05 | -0.4543 |  |
| 41-80 | 177 | 3.926e+05 | 0.3622 |  |
| 81-160 | 77 | 1.077e+06 | 1.906 |  |
| > 160 | 12 | 4.602e+05 |  | insufficient sample |

### E4 MFE profile

| mfe_r_bin | trades | mean_mfe_r | mean_realised_r | share_of_mfe_given_back | note |
|---|---|---|---|---|---|
| 0-1 | 327 | 0.4145 | -0.7245 | 2.748 |  |
| 1-2 | 130 | 1.446 | 0.1579 | 0.8908 |  |
| 2-4 | 95 | 2.771 | 1.391 | 0.498 |  |
| 4-8 | 28 |  |  |  | insufficient sample |
| > 8 | 6 |  |  |  | insufficient sample |

### E5 End-of-data positions (marked to the last close 2017-12-29; no end-date sensitivity, PO answer 5)

| set | trades | net_pnl | expectancy_r | top5_share |
|---|---|---|---|---|
| closed trades only (end-of-data positions excluded) | 576 | 1.621e+05 | 0.05474 | 1.777 |
| including end-of-data positions marked to last close | 586 | 4.264e+05 | 0.09769 | 0.8449 |

With the ten end-of-data positions the top-5 share is 84.5 %; without them it is above 100 % because the closed-trade net P&L is small (the top-5 instruments carry more than all closed trades together). Positions:

| ticker | entry_date | fill | last_close_marked | net_pnl | r_multiple | share_of_total_net_pnl |
|---|---|---|---|---|---|---|
| BA | 2017-07-12 | 195 | 281 | 1.067e+05 | 8.843 | 0.2503 |
| CI | 2017-05-08 | 145.2 | 182.6 | 4.072e+04 | 3.347 | 0.0955 |
| STZ | 2017-07-12 | 167.9 | 195.5 | 3.207e+04 | 2.657 | 0.07521 |
| VFC | 2017-07-31 | 44.61 | 53.86 | 2.885e+04 | 2.646 | 0.06767 |
| MAR | 2017-10-09 | 103.7 | 126 | 2.797e+04 | 3.329 | 0.06561 |
| DLTR | 2017-10-05 | 89.77 | 107.3 | 1.539e+04 | 2.689 | 0.03609 |
| HON | 2017-09-21 | 109.8 | 121.1 | 8312 | 2.506 | 0.01949 |
| FNF | 2017-11-02 | 25.14 | 26.11 | 4249 | 0.5615 | 0.009964 |
| CUBE | 2017-12-19 | 20.12 | 19.75 | -0.4371 | -0.4022 | -1.025e-06 |
| TTEK | 2017-11-29 | 9.534 | 9.063 | -1.496 | -0.459 | -3.507e-06 |

### E6 Alternative exit models, descriptive (all 35 #9 block X runs, stored outputs, `cm-0.1`)

35 configurations evaluated (the reference `m1/atr7x4` is one of them). Only the four marked `carries_a_verdict` are in the pr-0.5 family (section 4); the rest are descriptive and carry no verdict.

| run_no_9 | configuration | is_reference | carries_a_verdict | trades | net_cagr | gross_cagr | net_expectancy_r | net_max_drawdown | cagr_over_maxdd | output_hash |
|---|---|---|---|---|---|---|---|---|---|---|
| 613 | m1/atr5x2 | False | False | 694 | -0.0066 | 0.0218 | 0.0174 | -0.3664 | -0.0181 | 1b058a8760bc |
| 614 | m1/atr5x3 | False | False | 662 | -0.0013 | 0.0176 | 0.0098 | -0.3953 | -0.0033 | 085452698382 |
| 615 | m1/atr5x4 | False | False | 600 | 0.0148 | 0.0289 | 0.0680 | -0.3633 | 0.0408 | 64bb52d25560 |
| 616 | m1/atr7x4 | True | False | 586 | 0.0200 | 0.0341 | 0.0977 | -0.3614 | 0.0552 | 7e94ca28e474 |
| 617 | m1/atr15x4 | False | False | 545 | 0.0209 | 0.0335 | 0.1298 | -0.3552 | 0.0589 | 2a6bc2d1124e |
| 618 | m2/sma1 | False | False | 670 | 0.0187 | 0.0301 | 0.0945 | -0.2926 | 0.0639 | 11e265280ca3 |
| 619 | m2/sma2 | False | True | 625 | 0.0116 | 0.0205 | 0.0904 | -0.3403 | 0.0342 | c513e8b0752a |
| 620 | m2/sma3 | False | False | 575 | 0.0133 | 0.0228 | 0.1095 | -0.3440 | 0.0388 | 8e3995f8dabb |
| 621 | m3/donch1 | False | False | 582 | 0.0130 | 0.0229 | 0.0882 | -0.3516 | 0.0370 | bb87bc25c401 |
| 622 | m3/donch2 | False | True | 392 | 0.0311 | 0.0383 | 0.3521 | -0.3778 | 0.0823 | b9ddf49ff56b |
| 623 | m4/atr5x2/sma1 | False | False | 689 | -0.0050 | 0.0229 | 0.0179 | -0.3683 | -0.0136 | baf8f6e3ed21 |
| 624 | m4/atr5x2/sma2 | False | False | 676 | -0.0082 | 0.0204 | 0.0015 | -0.3845 | -0.0214 | eb1e84068caf |
| 625 | m4/atr5x2/sma3 | False | False | 673 | -0.0066 | 0.0218 | 0.0149 | -0.3662 | -0.0181 | 423f17381a77 |
| 626 | m4/atr5x3/sma1 | False | False | 668 | 0.0025 | 0.0195 | 0.0230 | -0.3126 | 0.0079 | 8cefbcaef1f1 |
| 627 | m4/atr5x3/sma2 | False | False | 682 | -0.0030 | 0.0156 | -0.0251 | -0.4000 | -0.0075 | 50324debf4dd |
| 628 | m4/atr5x3/sma3 | False | False | 664 | 0.0011 | 0.0199 | 0.0124 | -0.3712 | 0.0030 | d4477be9cd78 |
| 629 | m4/atr5x4/sma1 | False | False | 688 | 0.0117 | 0.0249 | 0.0391 | -0.2924 | 0.0400 | d548f9e1f375 |
| 630 | m4/atr5x4/sma2 | False | False | 676 | 0.0009 | 0.0146 | 0.0286 | -0.3757 | 0.0024 | c491e7970c40 |
| 631 | m4/atr5x4/sma3 | False | False | 635 | 0.0075 | 0.0205 | 0.0472 | -0.3773 | 0.0199 | b8ca9b1359b3 |
| 632 | m4/atr7x4/sma1 | False | False | 686 | 0.0173 | 0.0298 | 0.0769 | -0.2852 | 0.0608 | a4d3ba6ab2a4 |
| 633 | m4/atr7x4/sma2 | False | True | 664 | 0.0014 | 0.0143 | 0.0341 | -0.3783 | 0.0038 | 329187ce6de1 |
| 634 | m4/atr7x4/sma3 | False | False | 627 | 0.0064 | 0.0187 | 0.0532 | -0.3797 | 0.0169 | a0fb96341b0e |
| 635 | m4/atr15x4/sma1 | False | False | 670 | 0.0154 | 0.0279 | 0.0652 | -0.2943 | 0.0524 | cae87e37265e |
| 636 | m4/atr15x4/sma2 | False | False | 640 | 0.0059 | 0.0177 | 0.0443 | -0.3773 | 0.0157 | c3f15b4a0384 |
| 637 | m4/atr15x4/sma3 | False | False | 620 | 0.0065 | 0.0183 | 0.0624 | -0.3737 | 0.0173 | c07e6a00694d |
| 638 | m5/atr5x2/donch1 | False | False | 709 | -0.0063 | 0.0218 | 0.0179 | -0.3633 | -0.0173 | 0e16105d8b19 |
| 639 | m5/atr5x2/donch2 | False | False | 694 | -0.0066 | 0.0218 | 0.0174 | -0.3664 | -0.0181 | 1b058a8760bc |
| 640 | m5/atr5x3/donch1 | False | False | 661 | -0.0007 | 0.0167 | -0.0018 | -0.3937 | -0.0018 | bea9e9c6c7dc |
| 641 | m5/atr5x3/donch2 | False | False | 647 | -0.0013 | 0.0176 | 0.0010 | -0.3951 | -0.0033 | 2976194b17b9 |
| 642 | m5/atr5x4/donch1 | False | False | 662 | 0.0145 | 0.0272 | 0.0707 | -0.3441 | 0.0423 | d0f6479978a1 |
| 643 | m5/atr5x4/donch2 | False | False | 610 | 0.0150 | 0.0287 | 0.0770 | -0.3683 | 0.0406 | 26063f64e1d2 |
| 644 | m5/atr7x4/donch1 | False | False | 645 | 0.0198 | 0.0322 | 0.0862 | -0.3538 | 0.0559 | fae5fa367b0b |
| 645 | m5/atr7x4/donch2 | False | True | 603 | 0.0176 | 0.0312 | 0.0920 | -0.3560 | 0.0495 | 693b51885331 |
| 646 | m5/atr15x4/donch1 | False | False | 635 | 0.0122 | 0.0233 | 0.0735 | -0.3566 | 0.0343 | ac81799c49ed |
| 647 | m5/atr15x4/donch2 | False | False | 560 | 0.0198 | 0.0311 | 0.1185 | -0.3584 | 0.0553 | 26d758299a24 |

### S1 When cash skips arose (939 candidates skipped for cash; state at the prior close)

| year | candidates | filled | skipped_cash |
|---|---|---|---|
| 2000 | 10 | 10 | 0 |
| 2001 | 13 | 13 | 0 |
| 2002 | 18 | 16 | 2 |
| 2003 | 41 | 28 | 13 |
| 2004 | 76 | 38 | 38 |
| 2005 | 53 | 38 | 15 |
| 2006 | 74 | 27 | 47 |
| 2007 | 85 | 46 | 39 |
| 2008 | 21 | 21 | 0 |
| 2009 | 23 | 16 | 7 |
| 2010 | 123 | 36 | 87 |
| 2011 | 106 | 40 | 65 |
| 2012 | 106 | 37 | 69 |
| 2013 | 172 | 40 | 132 |
| 2014 | 175 | 44 | 131 |
| 2015 | 70 | 45 | 25 |
| 2016 | 151 | 47 | 102 |
| 2017 | 211 | 44 | 167 |

| open_positions_at_prior_close | candidates | skipped_cash |
|---|---|---|
| 0-4 | 160 | 1 |
| 5-9 | 779 | 436 |
| 10-14 | 563 | 478 |
| >= 15 | 26 | 24 |

| capital_invested_at_prior_close | candidates | skipped_cash |
|---|---|---|
| 0-25 % | 59 | 0 |
| 25-50 % | 87 | 0 |
| 50-75 % | 133 | 6 |
| 75-100 % | 1249 | 933 |

Skips arise almost only when 75-100 % of capital is invested (933 of 939) and 5 or more positions are open.

### S2 Skipped versus filled, signal-bar information only (medians; no tests)

| group | candidates | median_stop_distance_pct_of_trigger | median_C1 | median_C5 | unknown_C1_C5_count | unknown_C1_C5_share |
|---|---|---|---|---|---|---|
| skipped for cash | 939 | 6.137 | 0.1681 | -0.0615 | 365 | 0.3887 |
| filled | 586 | 7.032 | 0.2029 | -0.06888 | 191 | 0.3259 |

C1 and C5 are `unknown` for a third of candidates (36-month window with at least 12 index-down months not available); unknown values are counted here and ranked last in H-F6 / H-F7.

### S3 Counterfactual outcome of skipped candidates (**counterfactual, not realised**)

Stop and exit rules unchanged. A candidate not exited by 2017-12-29 is **censored** (marked to last close, flagged, never counted as realised). **No P&L is summed:** a changed fill changes later cash, so only the full portfolio re-runs below (S5, S6, H-F5..H-F7) may be read as an effect.

| group | candidates | censored | mean_r_pre_cost (all) | median_r_pre_cost (all) | mean_r_net_cm0.1 (all) | share_r_net_positive (all) | mean_r_pre_cost (excluding censored) | median_r_pre_cost (excluding censored) | mean_r_net_cm0.1 (excluding censored) | share_r_net_positive (excluding censored) | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| skipped for cash (counterfactual, not realised) | 939 | 45 | 0.299 | -0.1371 | 0.226 | 0.4388 | 0.2419 | -0.1731 | 0.1701 | 0.4206 |  |
| skipped by risk caps (counterfactual, not realised) | 3 | 0 |  |  |  |  |  |  |  |  | insufficient sample |
| filled candidates (realised R is in the trade log; same pre-cost definition) | 586 | 10 | 0.1596 | -0.3127 | 0.09769 | 0.3874 | 0.1156 | -0.3243 | 0.05474 | 0.3802 |  |

### S4 Same-bar contests

| fill_bars_with_candidates | contested_bars | candidates_in_contested_bars | mixed_bars | candidates_in_mixed_bars | skipped_cash_in_mixed_bars | precondition_min_mixed_bars | precondition_met |
|---|---|---|---|---|---|---|---|
| 942 | 301 | 887 | 75 | 236 | 143 | 30 | True |

The precondition (at least 30 mixed bars) is **met** (75 mixed bars), so H-F5..H-F7 were run (cap stayed 125).

## 3. S5 and S6: descriptive bracket runs (not hypotheses)

| run | label | fills | net CAGR | net max drawdown | net expectancy R | CAGR / abs(max DD) |
|---|---|---|---|---|---|---|
| reference (random ticker priority) | reference | 586 | 2.00 % | -36.14 % | 0.0977 | 0.0552 |
| S5 relaxed cash | RELAXED-CASH UPPER BOUND (descriptive; not a rule, not a hypothesis; cash constraint removed, no leverage claim) | 1423 | 9.02 % | -55.65 % | 0.1718 | 0.1622 |
| S6 oracle, best realised R first | ORACLE-NOT-A-RULE (uses realised outcomes; bracket only; not achievable) | 569 | 3.72 % | -35.64 % | 0.2342 | 0.1045 |
| S6 oracle, worst realised R first | ORACLE-NOT-A-RULE (uses realised outcomes; bracket only; not achievable) | 595 | 0.11 % | -41.28 % | 0.0628 | 0.0026 |

Equal-weight buy-and-hold of U0 (context for every strategy figure): 18.09 % CAGR. S5 is a descriptive upper bound with the cash constraint removed (all other rules unchanged; no leverage claim; the drawdown is much deeper). S6 uses future information (realised pre-cost R of each candidate) and is **oracle, not a rule**: it brackets what same-bar ordering could possibly change (CAGR between 0.11 % and 3.72 % against 2.00 % for the reference), never an achievable result. All three runs were repeated with equal hashes.

## 4. Hypotheses H-F1..H-F7 (14 primary tests)

Method as pre-registered (pr-0.5 §3.3): instrument-clustered bootstrap, 2000 resamples, seed 20261201, same resampled instruments in both arms; one-sided p = (1 + resamples not in the stated direction) / 2001; Benjamini-Hochberg q = 0.10 primary, Benjamini-Yekutieli and Bonferroni (14) as sensitivity; tests excluded as insufficient sample: 0. O1 = net expectancy R per trade (end-of-data marked to last close); O2 = share of MFE given back (H-F1..H-F4, lower better) or net CAGR / abs(max DD) (H-F5..H-F7, higher better; p from the 100 random orders).

| hypothesis | variant | verdict | O1 alt | O1 ref | O1 diff | raw p | BH | BY | Bonferroni | O2 in direction | windows same sign | 2x same sign | control (e) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-F1 | model 2: SMA50 breach only, 2 closes | **not supported** | 0.0904 | 0.0977 | -0.0073 | 0.5362 | 0.7518 | 1.0000 | 1.0000 | True | 3 of 5 | True | by (a) |
| H-F2 | model 3: Donchian 20-low trail only, 2 breaks | **not supported** | 0.3521 | 0.0977 | 0.2545 | 0.0090 | 0.1224 | 0.3981 | 0.1259 | True | 4 of 5 | True | by (a) |
| H-F3 | model 4: first of ATR(7)x4 trail or SMA50 breach (2 closes) | **not supported** | 0.0341 | 0.0977 | -0.0636 | 0.9345 | 0.9345 | 1.0000 | 1.0000 | False | 4 of 5 | True | by (a) |
| H-F4 | model 5: first of ATR(7)x4 trail or Donchian 20-low (2 breaks) | **not supported** | 0.0920 | 0.0977 | -0.0057 | 0.5907 | 0.7518 | 1.0000 | 1.0000 | False | 3 of 5 | False | by (a) |
| H-F5 | order same-bar candidates by widest initial stop % | **no evidence beyond the universe's own bias** | 0.1282 | 0.0977 | 0.0305 | 0.1624 | 0.4641 | 1.0000 | 1.0000 | False | 2 of 5 | False | False |
| H-F6 | order same-bar candidates by highest C1 relative strength | **no evidence beyond the universe's own bias** | 0.1202 | 0.0977 | 0.0225 | 0.1989 | 0.4641 | 1.0000 | 1.0000 | True | 3 of 5 | False | False |
| H-F7 | order same-bar candidates by lowest C5 volatility | **no evidence beyond the universe's own bias** | 0.1463 | 0.0977 | 0.0486 | 0.0330 | 0.1539 | 0.5005 | 0.4618 | True | 4 of 5 | True | False |

Conditions (a)-(g) per hypothesis (a = O1 in direction and BH <= 0.10 and BY and Bonferroni; b = O2 direction; c = same sign in >= 4 of 5 windows; d = same sign at 2x costs; e = control; f = closed trades only; g = top-1 and top-5 instruments removed):

| hypothesis | a (BH only) | a (all three) | b | c | d | e | f | g | O2 BH-adjusted p | concentrated alt / ref |
|---|---|---|---|---|---|---|---|---|---|---|
| H-F1 | False | False | True | False | True | True | False | False | 0.7518 | True / True |
| H-F2 | False | False | True | True | True | True | True | True | 0.1224 | True / True |
| H-F3 | False | False | False | True | True | True | True | True | 0.9345 | True / True |
| H-F4 | False | False | False | False | False | True | True | True | 0.7518 | True / True |
| H-F5 | False | False | False | False | False | False | True | True | 0.8086 | True / True |
| H-F6 | False | False | True | False | False | False | True | True | 0.4950 | True / True |
| H-F7 | False | False | True | True | True | False | True | True | 0.4641 | True / True |

**Reading (no result is a recommendation; failed hypotheses have equal prominence):**

- **No hypothesis reaches `evidence consistent with H` or `weak evidence`.** H-F1, H-F3, H-F4: O1 not better than the reference (differences -0.0073, -0.0636, -0.0057 R), not supported.
- **H-F2 (Donchian-20, 2 breaks) is the closest and is `not supported` under the rule as written:** O1 0.2545 R higher (raw p 0.0090), but the BH-adjusted p is 0.1224, above the pre-registered 0.10 (BY 0.3981, Bonferroni 0.1259), so (a) fails. Conditions (b), (c) (4 of 5 windows), (d), (f), (g) all hold. It trades only 392 times against 586 for the reference; it is the configuration #9 flagged as an isolated peak and it coincides with a result already seen (forking-path text). Because the family is 14 tests, the correction is strict; this is stated, not tuned.
- H-F5..H-F7 (same-bar ordering): O1 is nominally higher in all three, but the one-sided p are not small after correction, O2 direction and 2x-cost sign are mixed, and **none exceeds the 95th percentile of the 100 random orders** (O1 p95 = 0.1600; rules: 0.1282, 0.1202, 0.1463), so the label is `no evidence beyond the universe's own bias` for all three. The random orders have mean O1 0.1266 against the reference's 0.0977: the reference's own pseudo-random priority sits in the lower part of its own distribution, so the ordering effect is of the size of the randomness of the tie-break.
- Random-order control (100 draws): net CAGR p5-p95 1.26 % to 2.54 %, CAGR / abs(max DD) p5-p95 0.0351 to 0.0722; the reference (2.00 %) is inside this range.
- Ordering keys: ties 0 / 0 / 0 candidates (H-F5 / H-F6 / H-F7); unknown keys 0 / 556 / 556 (ranked last, counted).
- Sensitivity of the multiple-testing choice: BH with all 14 slots gives the same adjusted p as BH over the 14 tests (no test was excluded).

### Strategy-level metrics (reported, not optimised)

| run | trades | net CAGR | gross CAGR | net max DD | net expectancy R | CAGR / abs(max DD) | top-5 share | concentrated | net CAGR at 2x costs |
|---|---|---|---|---|---|---|---|---|---|
| reference | 586 | 2.00 % | 3.41 % | -36.14 % | 0.0977 | 0.0552 | 84.5 % | True | 0.64 % |
| H-F1 | 625 | 1.16 % | 2.05 % | -34.03 % | 0.0904 | 0.0342 | 167.0 % | True | 0.21 % |
| H-F2 | 392 | 3.11 % | 3.83 % | -37.78 % | 0.3521 | 0.0823 | 71.5 % | True | 2.41 % |
| H-F3 | 664 | 0.14 % | 1.43 % | -37.83 % | 0.0341 | 0.0038 | 1058.8 % | True | -1.13 % |
| H-F4 | 603 | 1.76 % | 3.12 % | -35.60 % | 0.0920 | 0.0495 | 92.7 % | True | 0.46 % |
| H-F5 | 584 | 1.73 % | 2.99 % | -36.81 % | 0.1282 | 0.0471 | 80.1 % | True | 0.47 % |
| H-F6 | 584 | 2.10 % | 3.50 % | -36.35 % | 0.1202 | 0.0578 | 84.4 % | True | 0.73 % |
| H-F7 | 576 | 2.29 % | 3.64 % | -36.09 % | 0.1463 | 0.0634 | 81.7 % | True | 0.94 % |

Equal-weight buy-and-hold of U0: 18.09 % CAGR. The top-5 share is not meaningful when net P&L is close to zero (H-F3). By year and regime: `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`.

Deflated Sharpe (N_trials = 8: reference, 4 exit alternatives, 3 orderings; dispersion from these 8 runs only; #9 evaluated 755 configurations before): reference 0.717, H-F1 0.579, H-F2 0.816, H-F3 0.398, H-F4 0.680, H-F5 0.674, H-F6 0.733, H-F7 0.760. Probabilities, not recommendations.

## 5. Survivorship and look-ahead

- Every figure is **optimistic and survivorship-biased** (U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date, D-017 caveats a-d). Candidates, skipped candidates and stopped-out names are survivors and past winners: counterfactual outcomes of skipped candidates and any alternative exit or ordering result are likely too favourable, the give-back figures describe survivors only. **No magnitude is inferred and no correction applied.**
- Controls: equal-weight buy-and-hold of U0 next to every strategy figure; the 100-draw random-order control for H-F5..H-F7; the unchanged reference for H-F1..H-F4. A result that does not beat its control is `no evidence beyond the universe's own bias`.
- Every analysis is defined so it can be re-run unchanged on a survivorship-free universe (#16, later re-check, not a blocker).
- Ordering keys use only the signal bar and bars before it (ATR(7) and the high at the signal bar; monthly C1 / C5 at the latest completed month-end <= signal bar); the oracle keys are in a separate module, not selectable as a hypothesis rule.

## 6. Integrity (pr-0.5 §4)

`integrity.json`: overall **PASS**.

- Reference first and reused runs: reference hash and all 5 other reused runs equal their recorded hashes; every repeat equal: True.
- Ordering keys at the signal bar: for 20 seeded signal bars (seed 20261205) the panel was cut at the bar, the three keys recomputed from scratch for the bar's candidates plus 50 seeded instruments, and values and rank order equal the full-data ones: True. A unit test additionally perturbs all bars after a signal bar and asserts identical keys.
- No same-close fill, fill inside the entry bar's range, entry after decision bar, one adjustment mode (split + dividend), protocol version `pr-0.5`, approval comment URL in every manifest, no trade from 2018, oracle label on the oracle runs, no hypothesis run uses an oracle key: True across 125 runs.
- Hold-out: panel ends 2017-12-29; guard: ok: loading past 2017-12-31 raises PermissionError. Source-scan test asserts the package never opens the hold-out. Hold-out opened: **no** (not burned).
- Awkward cases tested: two exit types (degenerate cells `insufficient sample`), equal ordering keys (deterministic fallback, counted), censored counterfactuals (flagged), unknown keys (ranked last, counted), windows with < 30 trades.

## 7. Limitations (stated, not hidden)

- Survivorship (above). One reference configuration, one snapshot, 2000-2017 only; no hold-out.
- The family is tested on mostly overlapping trades of the same instruments (bootstrap is clustered by instrument); the reference is concentrated (top-5 share 84.5 %) so O1 differences are fragile: conditions (f) and (g) were added by the protocol for this reason.
- The Donchian-2 variant has 392 trades against 586 for the reference; fewer trades make its per-trade expectancy noisier.
- The new-run budget lists no repeat for the four X-2x runs; their determinism is covered by the identical engine path (all 12 repeated runs and 6 reused runs reproduce).
- The 100 random orders use a random per-ticker priority (the same kind as the reference's sha1 priority); a per-candidate random order would be a different control and was not run.
- S1 states the book at the prior close, not after earlier same-bar fills.

## 8. Files

`run_index.csv`, `manifests.jsonl` (125 manifests, hashes, seeds, approval URL), `analysis.json`, `integrity.json`, `A_tie_out.csv`, `E1..E6`, `S1..S4`, `S5_S6_relaxed_cash_and_oracle.csv`, `H_tests.csv`, `H_windows.csv`, `H_strategies.csv`, `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`. Raw data, snapshots and per-run trades stay in gitignored `research/data` and `research/runs`. Reproduce: `cd research && uv run python -m apexres.a06f.cli run --phase ref|reused|exit|order|desc`, then `... analyse --out ..`, `... integrity --out ..`, `... report --out ..`.
