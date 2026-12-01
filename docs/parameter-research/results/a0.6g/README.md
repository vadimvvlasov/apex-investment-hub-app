# A0.6g evidence report: sizing and exposure follow-up (protocol pr-0.6)

> **RESEARCH — optimistic, survivorship-biased; not product data.** U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date. **Direction of the bias: results (including the 18.09 % buy-and-hold of U0) are likely too favourable; no magnitude is inferred and no correction applied.** Relaxed-cash and exposure-changing results are **upper bound, not a rule**.

Evidence only. This report recommends no default, accepts no threshold, changes no M-xxx / D-xxx status (D-010 and D-011 stay OPEN), adopts no sizing, exposure or cap rule and proves no edge (`00` §0.1, §12.2). Development period 2000-01..2017-12 only; the 2018+ hold-out was **not opened** (not loaded; guard test and integrity check below).

**Forking-path disclosure (pr-0.6 §3.4, text unchanged):** The reference configuration and this analysis follow from earlier results that were already known. The #9 block R results (90 configurations; best by CAGR / max drawdown was `leg0.5/camp2.0/port10.0/day4.0/target`, a configuration with 0.5 % legs and an add-on trigger) were seen before the hypotheses H-G1 and H-G2 were written; the `risk_per_leg_pct` values 0.5 and 2 were already evaluated in block R, so H-G1 in particular is not independent of a result already seen. The #23 results were also seen: 939 of 1,528 candidates skipped for lack of cash, 933 of them at 75-100 % of capital invested, relaxed-cash 9.02 % net CAGR with max drawdown -55.6 %, 3 skips by risk caps, 7 of 7 hypotheses not supported, equal-weight buy-and-hold of U0 18.09 %. The two hypotheses, their direction, the controls and the verdict rule were fixed before any run of this analysis and were not tuned on any result of it. The number of tests is disclosed: 2 hypotheses, 4 primary tests, and the strategy runs listed in pr-0.6 §6. The universe consists of current index constituents, so the results are survivor-biased and optimistic; they are an upper bound, not an estimate of live performance.

**Counts:** hypotheses = 2, primary tests = 4, strategy runs = 209 (cap 209; 5 reused-by-hash verification runs, 204 new), random-subset draws = 100 per arm (200 runs, controls, not trials). Every result below belongs to this set.

## 1. What was run

*U0 label: optimistic, survivorship-biased (current S&P 500 + S&P MidCap 400 constituents); likely too favourable; upper bound, not a rule.*

- Protocol `pr-0.6` (`protocol-pr-0.6.md`), approved by the PO: https://github.com/vadimvvlasov/apex-investment-hub-app/issues/25#issuecomment-7305083062 (cited in every manifest, field `po_approval_ref`).
- Snapshot `snap-20261201-aaa4b532` (sha256 re-verified at every engine start, no re-fetch). Run batch executed on code commit(s) `49f54ab700`, `dirty` = ['False'].
- **Reference reproduction: PASS.** R-ref output hash `7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c` equals the #9 hash (run 705 = run 616). The 4 other reused runs (#9 754, 669, 723 and the #23 relaxed-cash run) were re-executed and equal their recorded hashes: True. Both repeats equal their runs: True.
- **Same candidate pool in the three arms: 1528 candidates, identical** (`tk, leg, ep, sb, fill, st0, xp, xpx, rsn` equal row by row).
- Run accounting: 209 = 5 reused (R-ref, R-ref-2x, G-1x H-G1, G-1x H-G2, D-relaxed) + 2 at 2x costs + 2 repeats of those + 200 random-subset draws (100 per arm). No run outside the cap, no contingency used.
- **Tie-out to #23 / #9: PASS on all 13 items** (table below).

| item | #23 / #9 figure | this analysis | match |
|---|---|---|---|
| filled trades | 586 | 586 | True |
| entry candidates | 1528 | 1528 | True |
| skipped for cash | 939 | 939 | True |
| skipped for cash at 75-100 % invested | 933 | 933 | True |
| skipped by risk caps | 3 | 3 | True |
| relaxed-cash net CAGR % | 9.02 | 9.02 | True |
| relaxed-cash max drawdown % | -55.6 | -55.6 | True |
| relaxed-cash hash prefix (5413e8f3...77265) | 5413e8f3...77265 | 5413e8f3...77265 | True |
| reference net CAGR % | 2.0 | 2.0 | True |
| reference max drawdown % | -36.14 | -36.14 | True |
| top-5 instruments share of net P&L % | 84.5 | 84.5 | True |
| buy-and-hold of U0 CAGR % | 18.09 | 18.09 | True |
| buy-and-hold of U0 max drawdown % | -53.56 | -53.56 | True |

- **Deviation note (reference portfolio cap).** `pr-0.6` §1 states the reference carries a 10 % portfolio open-risk cap; the code reference (`pr-0.3` §3.12, `config.REFERENCE`) has 20 %. Run 705 (`leg1.0/camp2.0/port10.0/day4.0/none`) and run 616 (20 %) have the **same output hash**, so the reference output is identical either way. As §6 lists run 705 and the arms 669 / 723 (all at 10 %), R-ref was executed with the 10 % specification; the arms differ from it only in `risk_per_leg_pct`. The reused 2x comparator (run 754) and the #23 relaxed-cash run use the 20 % specification of the code reference. The largest open risk observed in any non-relaxed run was 8.1 % of equity, so a 10 % portfolio cap could not bind in the reference, the arms or R-ref-2x; this is read from stored outputs, no extra run was made. Reported for PO / QA review; no protocol change was made.
- Engine edits (no change to run behaviour or hashes, verified by the reference and 4 other reused hashes): the replay marks a candidate skipped by the daily new-risk cap with status 5 (portfolio / campaign cap stays 3; skip counts unchanged), and the engine has a `subset_fn` hook for the random-subset replay (default off). Manifest field `n_pool` in the 200 subset manifests holds the number of replayed candidates (= n_arm); the pool size 1,528 is in `candidate_pool_check` (cosmetic).

## 2. Descriptive tables (no hypothesis; not in the multiple-testing count)

*U0 label: optimistic, survivorship-biased (current S&P 500 + S&P MidCap 400 constituents); likely too favourable; upper bound, not a rule.*

Development period. Count cells are counts; rate cells with fewer than 30 trades would show `insufficient sample` (none occurs in these tables). Relaxed cash is **UPPER BOUND, NOT A RULE**: the cash constraint is removed, so the share invested exceeds 100 % (no leverage claim).

Equal-weight buy-and-hold of U0 next to every strategy figure: **18.09 % CAGR, max drawdown -53.56 %** (optimistic upper bound).

### D1 Exposure over time

| run | month_end_mean_share_invested | month_end_mean_open_positions | time_weighted_mean_share_invested | time_weighted_idle_capital | share_of_months_over_75pct_invested | months | invested_exceeds_100pct |
|---|---|---|---|---|---|---|---|
| reference | 0.6069 | 5.824 | 0.6451 | 0.3549 | 0.4769 | 216 | False |
| H-G1 (leg 0.5 %) | 0.5395 | 8.477 | 0.5743 | 0.4257 | 0.3796 | 216 | False |
| H-G2 (leg 2 %) | 0.6677 | 4.028 | 0.7024 | 0.2976 | 0.5278 | 216 | False |
| relaxed cash (#23) | 2.191 | 14.33 | 2.356 | -1.356 | 0.6528 | 216 | True |

By year: `D1_exposure_by_year.csv`. The reference is invested 64.5 % of the time-weighted equity on average (35.5 % idle), H-G1 57.4 %, H-G2 70.2 %; the relaxed-cash run 235.6 % (above 100 %, upper bound).

### D2 Drawdown vs capital deployed

| run | net_cagr | max_drawdown | trough_date | share_invested_at_trough | open_positions_at_trough | time_weighted_mean_exposure | net_cagr_per_unit_mean_exposure |
|---|---|---|---|---|---|---|---|
| reference | 0.01996 | -0.3614 | 2010-08-26 | 0.8817 | 7 | 0.6451 | 0.03094 |
| H-G1 (leg 0.5 %) | 0.01974 | -0.2438 | 2009-10-30 | 0.8437 | 11 | 0.5743 | 0.03437 |
| H-G2 (leg 2 %) | 0.01666 | -0.4836 | 2010-07-02 | 0.3653 | 2 | 0.7024 | 0.02372 |
| relaxed cash (#23) | 0.09023 | -0.5565 | 2016-11-04 | 1.955 | 9 | 2.356 | 0.03829 |
| buy-and-hold of U0 (equal weight) | 0.1809 | -0.5356 |  | 1 |  | 1 | 0.1809 |

The ratio of net CAGR to mean exposure is descriptive, not an objective. The drawdown trough of the 2 % arm happens with few positions open (a few large legs), that of the 0.5 % arm with many small ones.

### D3 Decomposition of the gap (descriptive, **not additive causal shares**)

| step | net_cagr | max_drawdown | label |
|---|---|---|---|
| 0 reference (cash-limited) | 0.01996 | -0.3614 | reference |
| 1 relaxed cash (#23 S5, reused by hash) | 0.09023 | -0.5565 | UPPER BOUND, NOT A RULE (cash constraint removed; share invested above 100 %; no leverage claim) |
| 2 equal-weight buy-and-hold of U0 | 0.1809 | -0.5356 | optimistic upper bound (U0 survivorship) |
| context: S&P 500 TR buy-and-hold | 0.05414 | -0.5525 | context (benchmark of C1, pr-0.4 §3.1) |
| difference step 1 minus 0 (cash limits) | 0.07027 | -0.1951 | descriptive, not an additive causal share |
| difference step 2 minus 1 (the strategy's own entries and exits plus universe composition) | 0.09068 | 0.02089 | descriptive, not an additive causal share |
| difference U0 buy-and-hold minus S&P 500 TR (how much of the buy-and-hold figure belongs to U0 itself) | 0.1268 | 0.01693 | descriptive, context |

Step 1 = cash limits; step 2 = the strategy's own entries and exits **plus** universe composition (U0 buy-and-hold also owns the survivors). The relaxed-cash run also changes drawdown and the order in which capital is used. S&P 500 TR over the same period gives 5.41 % CAGR: the U0 buy-and-hold figure is far above the index, which is the survivorship signature, not a strategy property.

### D4 Buy-and-hold of U0

| series | cagr | max_drawdown |
|---|---|---|
| buy_and_hold_U0 | 0.1809 | -0.5356 |
| sp500_tr | 0.05414 | -0.5525 |

| year | buy_and_hold_U0_return | sp500_tr_return |
|---|---|---|
| 2000 | 0.2596 | -0.09104 |
| 2001 | 0.2126 | -0.1189 |
| 2002 | -0.04552 | -0.221 |
| 2003 | 0.5568 | 0.2868 |
| 2004 | 0.2665 | 0.1088 |
| 2005 | 0.1366 | 0.04912 |
| 2006 | 0.2339 | 0.1579 |
| 2007 | 0.08473 | 0.05494 |
| 2008 | -0.3173 | -0.37 |
| 2009 | 0.5312 | 0.2646 |
| 2010 | 0.2935 | 0.1506 |
| 2011 | 0.0334 | 0.02112 |
| 2012 | 0.2322 | 0.16 |
| 2013 | 0.4186 | 0.3239 |
| 2014 | 0.1641 | 0.1369 |
| 2015 | 0.02081 | 0.01384 |
| 2016 | 0.2368 | 0.1196 |
| 2017 | 0.2641 | 0.2183 |

### D5 Skips and cap binding per run (portfolio 10 % and daily 4 % caps descriptive only)

| run | candidates | fills | skipped_cash | skipped_cash_at_0-25%_invested | skipped_cash_at_25-50%_invested | skipped_cash_at_50-75%_invested | skipped_cash_at_75-100%_invested | skipped_portfolio_risk_cap | skipped_daily_risk_cap | skipped_other_not_sizable | days_with_a_cap_binding | max_open_risk_share_of_equity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| reference | 1528 | 586 | 939 | 0 | 0 | 6 | 933 | 0 | 3 | 0 | 2 | 0.0614 |
| H-G1 (leg 0.5 %) | 1528 | 841 | 687 | 0 | 1 | 7 | 679 | 0 | 0 | 0 | 0 | 0.05471 |
| H-G2 (leg 2 %) | 1528 | 403 | 1113 | 0 | 0 | 8 | 1105 | 0 | 12 | 0 | 6 | 0.08058 |
| relaxed cash (#23) | 1528 | 1423 | 0 | 0 | 0 | 0 | 0 | 14 | 91 | 0 | 40 | 0.2141 |

Portfolio cap is checked first; a candidate counted under the daily cap passed the portfolio cap. Cash skips dominate in all three real runs (933 / 679 / 1,105 at 75-100 % invested); the portfolio cap never skipped a candidate; the daily cap skipped 3 / 0 / 12. The largest open risk observed was 8.1 % of equity (`max_open_risk_share_of_equity`).

### D6 Concentration per run (reported, not a gate)

| run | trades | net_pnl | top1_instrument | top1_share_of_net_pnl | top5_share_of_net_pnl | concentrated_top5_over_50pct | end_of_data_positions | end_of_data_share_of_net_pnl |
|---|---|---|---|---|---|---|---|---|
| reference | 586 | 4.264e+05 | BA | 0.2503 | 0.8449 | True | 10 | 0.6198 |
| H-G1 (leg 0.5 %) | 841 | 4.208e+05 | BA | 0.1651 | 0.5965 | True | 16 | 0.4403 |
| H-G2 (leg 2 %) | 403 | 3.457e+05 | LUV | 0.3561 | 1.361 | True | 9 | 0.4819 |
| relaxed cash (#23) | 1423 | 3.722e+06 | BA | 0.1168 | 0.3432 | False | 50 | 0.6891 |

Shares above 100 % occur when the net P&L is small and the top-5 instruments carry more than the total (as in #23); the `concentrated` flag (top-5 > 50 %) is true for all three real runs.

### D7 #9 block R, read-only (90 stored outputs, not re-executed)

90 configurations in block R (755 in #9 in total). These values were seen before this protocol (pr-0.6 §3.4). Full table: `D7_block_R_9_read_only.csv`; the three rows used here (`risk_per_leg_pct` 0.5 / 1 / 2 with caps 2 / 10 / 4 and no add-on):

| run_no_9 | risk_per_leg_pct | max_campaign_risk_pct | max_portfolio_open_risk_pct | daily_new_risk_pct | addon_trigger | trades | net_cagr | gross_cagr | net_max_drawdown | cagr_over_maxdd | net_expectancy_r | used_as_arm_or_reference_in_A0.6g | output_hash |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 669 | 0.5 | 2 | 10 | 4 | none | 841 | 0.0197 | 0.0319 | -0.2438 | 0.0810 | 0.1159 | True | 06441a90aa97 |
| 705 | 1 | 2 | 10 | 4 | none | 586 | 0.0200 | 0.0341 | -0.3614 | 0.0552 | 0.0977 | True | 7e94ca28e474 |
| 723 | 2 | 2 | 10 | 4 | none | 403 | 0.0167 | 0.0312 | -0.4836 | 0.0345 | 0.0920 | True | b87e9471f1b6 |

### D8 Random-subset control summary (100 draws per arm)

| arm | metric | draws | evaluable | mean | p5 | p50 | p95 |
|---|---|---|---|---|---|---|---|
| H-G1 (0.5 %) | net_cagr | 100 | 100 | 0.0230 | 0.0129 | 0.0232 | 0.0322 |
| H-G1 (0.5 %) | max_drawdown | 100 | 100 | -0.1705 | -0.2069 | -0.1680 | -0.1357 |
| H-G1 (0.5 %) | cagr_over_abs_max_drawdown | 100 | 100 | 0.1384 | 0.0719 | 0.1321 | 0.2113 |
| H-G1 (0.5 %) | fills | 100 | 100 | 610.7700 | 592.0000 | 610.0000 | 628.0500 |
| H-G1 (0.5 %) | share_invested_mean | 100 | 100 | 0.4607 | 0.4465 | 0.4607 | 0.4784 |
| H-G2 (2.0 %) | net_cagr | 100 | 100 | 0.0178 | -0.0035 | 0.0177 | 0.0398 |
| H-G2 (2.0 %) | max_drawdown | 100 | 100 | -0.3038 | -0.4105 | -0.2925 | -0.2236 |
| H-G2 (2.0 %) | cagr_over_abs_max_drawdown | 100 | 100 | 0.0669 | -0.0085 | 0.0596 | 0.1653 |
| H-G2 (2.0 %) | fills | 100 | 100 | 224.3600 | 210.9500 | 225.0000 | 243.0000 |
| H-G2 (2.0 %) | share_invested_mean | 100 | 100 | 0.5264 | 0.5022 | 0.5252 | 0.5516 |

Every draw replays n_arm candidates of the arm's pool through the unchanged portfolio replay; all 100 draws of both arms realised fewer fills than n_arm (cash skips), {'H-G1': 100, 'H-G2': 100}.

## 3. Hypotheses H-G1 and H-G2 (4 primary tests)

*U0 label: optimistic, survivorship-biased (current S&P 500 + S&P MidCap 400 constituents); likely too favourable; upper bound, not a rule.*

Method as pre-registered (pr-0.6 §3.3): O1 = net CAGR / abs(net max drawdown), O2 = net CAGR, both portfolio level on the same 1,528-candidate pool; one-sided p = (1 + draws with a value >= the arm's) / 101 from the 100 random-subset draws of the arm; Benjamini-Hochberg q = 0.10 primary, Benjamini-Yekutieli and Bonferroni (4 tests) as sensitivity; tests excluded as insufficient sample: 0.

| hypothesis | arm | verdict | O1 arm | O1 ref | O2 arm (net CAGR) | O2 ref | O1 raw p | BH | BY | Bonferroni | O1 p95 of draws | windows same sign | 2x same sign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-G1 | `risk_per_leg_pct` 0.5 % vs 1 % | **no evidence beyond the universe's own bias** | 0.0810 | 0.0552 | 1.97 % | 2.00 % | 0.9406 | 0.9406 | 1.0000 | 1.0000 | 0.2113 | 1 of 5 | True |
| H-G2 | `risk_per_leg_pct` 2.0 % vs 1 % | **not supported (opposite direction); no evidence beyond the universe's own bias** | 0.0345 | 0.0552 | 1.67 % | 2.00 % | 0.6832 | 0.9406 | 1.0000 | 1.0000 | 0.1653 | 1 of 4 | True |

Conditions (a)-(g): a = O1 higher and BH <= 0.10 (and BY and Bonferroni for the full label); b = O2 higher; c = same sign in >= 4 of 5 daily validation windows; d = same sign at 2x costs; e = O1 above the 95th percentile of the 100 draws; f = same sign with end-of-data positions excluded; g = same sign with the top-1 and top-5 reference instruments removed.

| hypothesis | a (BH only) | a (all three) | b | c | d | e | f | g | O2 BH-adjusted p | concentrated arm / ref | below buy-and-hold of U0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-G1 | False | False | False | False | True | False | True | True | 0.9406 | True / True | True |
| H-G2 | False | False | False | False | True | False | True | True | 0.9406 | True / True | True |

**Reading (no result is a recommendation; failed hypotheses have equal prominence):**

- **H-G1 (0.5 % legs) is `no evidence beyond the universe's own bias`.** O1 is nominally higher (0.0810 vs 0.0552, mostly through a shallower drawdown: -24.38 % vs -36.14 %), but net CAGR is not higher (1.97 % vs 2.00 %), the rank p against random subsets of the same size is 0.9406 (random subsets reach a mean O1 of 0.1384, p95 0.2113), the direction holds in only 1 of 5 windows, so (a), (b), (c) and (e) fail; (d), (f), (g) hold. The 0.5 % arm fills more trades (841 vs 586) and spreads P&L (top-5 share 59.7 % vs 84.5 %), but that is diversification across the same candidate pool, and a random pick of that many candidates does better on this measure. Its direction was already visible in #9 block R (non-independence disclosed above).
- **H-G2 (2 % legs) is `not supported (opposite direction); no evidence beyond the universe's own bias`.** O1 is lower than the reference (0.0345 vs 0.0552); the arm fills 403 trades against 586, its drawdown is deeper (-48.36 % vs -36.14 %), net CAGR 1.67 % vs 2.00 %. The pre-registered direction (higher) is not met; reported with equal prominence, no second one-sided test added.
- **Mandatory note on H-G2.** The result for H-G2 reflects the binding of the portfolio 10 % and daily 4 % risk limits (held constant, PO answer 3) **and** the cash constraint together with the leg size, not leg size alone: with 2 % legs the limits allow 5 open positions and 2 new entries per day. Observed binding (D5): the daily cap skipped 12 candidates on 6 days, the portfolio cap none, and cash skipped 1,113; so most of the lost fills are cash-driven, but the design (caps held at the reference, not varied) cannot separate leg size from the limits, and varying them needs a new PO decision.
- **How to read (c), (d), (f), (g) for H-G2.** These four conditions are computed as "same sign as the full-period O1 difference". For H-G2 that difference is negative, so (d), (f), (g) read True and (c) 1 of 4 although the pre-registered direction is "higher". The verdict is decided by (a) and (e) only; the other conditions do not mean partial support.
- **Upper bound, not a rule.** Both arms change the capital deployed per position and are labelled upper bound, not a rule; no leverage claim (invested capital never exceeded equity in any non-relaxed run, `integrity.json`). Neither arm is a sizing recommendation. D-010 and D-011 stay OPEN.
- **Control and buy-and-hold.** Neither arm exceeds the 95th percentile of its random-subset draws (e fails for both), so both carry "no evidence beyond the universe's own bias". Both arms are far below equal-weight buy-and-hold of U0 (18.09 % CAGR, max drawdown -53.56 %) and carry the context label "below buy-and-hold of U0"; this is context, not a gate. The U0 buy-and-hold figure is an optimistic upper bound.
- Conditions (f) and (g) are computed by rebuilding the equity curve from the stored trade logs without re-simulating cash (a stated approximation of "removed from both arms"); the rebuild from the full log equals the stored equity to within 4.7e-10 currency units (reference), see `integrity.json`.

### Strategy-level metrics (reported, not optimised)

| run | trades | net CAGR | gross CAGR | net max DD | net expectancy R | CAGR / abs(max DD) | mean share invested | top-5 share | concentrated | net CAGR at 2x costs |
|---|---|---|---|---|---|---|---|---|---|---|
| reference | 586 | 2.00 % | 3.41 % | -36.14 % | 0.0977 | 0.0552 | 64.5 % | 84.5 % | True | 0.64 % |
| H-G1 | 841 | 1.97 % | 3.19 % | -24.38 % | 0.1159 | 0.0810 | 57.4 % | 59.7 % | True | 0.74 % |
| H-G2 | 403 | 1.67 % | 3.12 % | -48.36 % | 0.0920 | 0.0345 | 70.2 % | 136.1 % | True | 0.23 % |
| relaxed_cash_upper_bound (UPPER BOUND, NOT A RULE) | 1423 | 9.02 % | 14.65 % | -55.65 % | 0.1718 | 0.1622 | 235.6 % | 34.3 % | False | n/a |

Zero-cost reference (#9 `ref/cost0.0x`, hash `656a56b9...`, stored output, not re-executed): net CAGR 3.41 %, max drawdown -33.46 %. The gross column above comes from the same runs (zero-cost replay of the logged trades). Equal-weight buy-and-hold of U0: 18.09 %. The top-5 share is not meaningful when net P&L is close to zero. By year and regime: `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`.

Deflated Sharpe (N_trials = 3: reference and the two arms; the 200 draws are controls, not trials; dispersion from these 3 runs only; #9 evaluated 755 configurations before): reference 0.824, H-G1 0.854, H-G2 0.754. Probabilities, not recommendations.

## 4. Survivorship and look-ahead

*U0 label: optimistic, survivorship-biased (current S&P 500 + S&P MidCap 400 constituents); likely too favourable; upper bound, not a rule.*

- Every figure is **optimistic and survivorship-biased** (U0 = current S&P 500 and S&P MidCap 400 constituents on the snapshot date, D-017 caveats a-d). Candidates, skipped candidates and instruments are survivors and past winners; sizing and exposure gains and the 18.09 % buy-and-hold are **likely too favourable**. **No magnitude is inferred and no correction applied.**
- Controls in every verdict: equal-weight buy-and-hold of U0 (context next to every strategy figure, with its own drawdown), the 100-draw random-subset control per arm, the unchanged reference as comparator. A result that does not beat its control is "no evidence beyond the universe's own bias".
- Every table and hypothesis is defined so it can be re-run unchanged on a survivorship-free universe (#16, later re-check, not a blocker); a result that disappears there is attributed to survivorship and membership look-ahead. No result adopts a sizing, exposure or cap rule.
- Subset draws select candidate rows by position only (seeded, `[20261201, d, arm]`); no market data is read by the draw, so no draw reads data after the signal bar of its candidates.

## 5. Integrity (pr-0.6 §4)

`integrity.json`: overall **PASS**.

- Reference first and reused runs: reference hash and the 4 other reused runs equal their recorded hashes; both repeats equal: True.
- Same candidate pool (1,528, ids and fields) in the three arms: True.
- Subset draws: all 200 subsets have exactly n_arm distinct candidates from the arm's pool, equal seeds reproduce the draw, seeds are recorded: True. A unit test additionally asserts size, distinctness, determinism and that the draw code reads no market data.
- Valid combinations and no leverage: every run uses a `risk_per_leg_pct` in {0.5, 1, 2} not above the campaign cap and no add-on; invested capital never exceeds equity in the 208 non-relaxed runs (max observed 1.000); the relaxed-cash run (upper bound) reaches 10.75.
- No same-close fill, fill inside the entry bar's range, entry after decision bar, one adjustment mode (split + dividend), protocol version `pr-0.6`, approval URL in every manifest, U0 and upper-bound labels where required, no trade from 2018, all manifests `dirty` = false: True across 209 runs (any dirty: False).
- Log-based equity rebuild equals the stored equity of all 6 arm/reference runs (max abs error 1.9e-09): True.
- Hold-out: panel ends 2017-12-29; guard: ok: loading past 2017-12-31 raises PermissionError. A unit test asserts no bar dated >= 2018-01-01 is readable and the package never opens the hold-out. Hold-out opened: **no** (not burned).
- Awkward cases tested: cap binding counted by reason, draws with fewer fills than n_arm (reported), < 30 trades (`insufficient sample`, window H-G2 2008-09 has 27 trades), unknown values reported as `unknown`/`n/a`, censored end-of-data positions (flagged, tested via the rebuild).

## 6. Limitations (stated, not hidden)

- Survivorship (above). One reference configuration, one snapshot, 2000-2017 only; no hold-out. Trades are overlapping across arms (the same candidate pool), so the three runs are not independent.
- The p-values come from random subsets of the same size and answer "does this arm beat random selection of that many candidates" (resolution 1/101); comparison with the reference is carried by (a) direction and (b)-(g). Random subsets of n_arm candidates fill fewer positions than n_arm and are less cash-constrained, so they are a demanding control for O1.
- (f) and (g) are log-based rebuilds without cash re-simulation (freed cash is not redeployed).
- The reference portfolio cap deviation (section 1) and the cosmetic `n_pool` field of the subset manifests.
- Caps are held constant; the report cannot separate leg size from the limits (mandatory note in section 3).
- Window 2008-09 of H-G2 has 27 trades (`insufficient sample`), leaving 4 evaluable windows (still enough for (c)).

## 7. Files

`run_index.csv`, `manifests.jsonl` (209 manifests, hashes, seeds, approval URL), `analysis.json`, `integrity.json`, `A_tie_out.csv`, `D1..D8` (`D1_exposure_summary`, `D1_exposure_by_year`, `D2_...`, `D3_...`, `D4_...` x2, `D5_...`, `D6_...`, `D7_...`, `D8_...`), `H_tests.csv`, `H_windows.csv`, `H_strategies.csv`, `H_strategy_by_year.csv`, `H_strategy_by_regime.csv`. Raw data, snapshots and per-run trades stay in gitignored `research/data` and `research/runs`. Reproduce: `cd research && uv run python -m apexres.a06g.cli run --phase ref|reused|new|subset`, then `... analyse --out ..`, `... integrity --out ../.../integrity.json`, `... report --out ..` (results directory `docs/parameter-research/results/a0.6g/`).
