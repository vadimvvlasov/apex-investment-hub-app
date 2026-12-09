# Protocol `pr-0.8` — A0.10 (spec v2 baseline and one-at-a-time parameter variants)

| | |
|---|---|
| **Task** | A0.10 (issue #38). Run task: A0.11 (issue #39). Parent protocols: [`protocol.md`](protocol.md) `pr-0.3` (windows §4, costs §5.5, integrity §6, data checks §7.3), [`protocol-pr-0.7.md`](protocol-pr-0.7.md) (U0-PIT definition, label string, counting method). Content of the parents is unchanged; this file adds a new baseline, a variation grid and a run plan for spec v2. |
| **Status** | `APEX-PROPOSAL`, **revision 1**. Needs PO approval (G1) before any A0.11 run. Any PO edit = new revision. |
| **Prepared** | 2026-12-09 |
| **Binding input** | PO G1 answers on #38 ([comment 7554985766](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/38#issuecomment-7554985766)); PM grooming ([comment 7554907902](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/38#issuecomment-7554907902)); D-001…D-014 (v2) in `06` "Spec v2 decisions (A0.9)" ([PO decisions, #37 comment 7554616871](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871); [G1 answers #37, comment 7554506462](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462); [PO clarifications #37, comment 7554679602](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554679602)); D-017, D-018 (ACCEPTED). Source of all rule values: spec v2, SRC-30, [`po-strategy-spec-v2.md`](../source-research/sources/po-strategy-spec-v2.md), mapped in [`spec-v2-mapping.md`](../source-research/spec-v2-mapping.md). |

> **This protocol accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision** (`00` §0.1).
> It is evidence planning only. D-001…D-012 (v2) are ACCEPTED as research pr-0.8 baseline only (not product
> defaults, not Strategy Profile values); **D-013 and D-014 stay OPEN** (deferred); **D-015 stays OPEN**;
> M-017…M-027 are proposals pending #40, not registry entries. Every value below is copied from spec v2, a PO
> comment or a parent protocol; engine-only values are labelled "implementation placeholder, not a baseline"
> (§3). Engineer readings of variant names are labelled `L` and need PO confirmation (§4, §11). The spec v2 R0
> tie-break is **not applied** anywhere (#37 G1 answer 5). Nothing is run in A0.10. Results of A0.11 are evidence
> only and are never presented as recommendations.

Sections of this file are `pr-0.8 §n`; `§n` without a file name refers to `protocol.md` (`pr-0.3`);
`pr-0.7 §n` refers to `protocol-pr-0.7.md`. "Spec" = spec v2 (SRC-30).

**Mandatory label strings** (every table, CSV, page and manifest of A0.11):

- U0-PIT arm (copied from `pr-0.7`): "U0-PIT: survivorship-reduced, not survivorship-free; S&P 500 only. Evidence only; hold-out 2018+ closed. A U0 vs U0-PIT difference mixes removal of membership look-ahead with the exclusion of the S&P 400; the U0 restricted to current S&P 500 members arm separates the two only descriptively."
- U0 arm (D-017 caveat (a)): "U0: optimistic, survivorship-biased. Evidence only; hold-out 2018+ closed."
- Every pr-0.8 result: "pr-0.8 spec v2 research baseline: evidence only, not a default. PROPOSED rules (M-017…M-027) are APEX-PROPOSAL, pending #40. Implementation placeholders are not baselines."

## pr-0.8 §0. Binding decisions

| # | Item | Decision (source) | Applied in |
|---|---|---|---|
| 1 | Data basis | "(c) U0-PIT for the one-at-a-time sweep; U0 baseline-only as reference. A0.11 runs wait for #33 (A0.6m). Protocol states R3/R23 not covered by either universe." (#38 G1 answer 1) | §6, §8 |
| 2 | PROPOSED rules | "(a) use spec v2 values in research baseline, labelled 'APEX-PROPOSAL, pending #40'. No registry change." (#38 G1 answer 2) | §2 |
| 3 | Not-decided items the engine needs | "(a) fixed labelled implementation placeholders, identical in every run, listed in protocol, never reported as baseline." (#38 G1 answer 3) | §3 |
| 4 | Variation scope | "(a) all spec v2 parameters one at a time; six priority blocks reported first." (#38 G1 answer 4) | §4 |
| 5 | Window | "(a) dev 2000-01..2017-12, 2018+ hold-out stays closed; limitation (only 2008 crisis covered) stated." (#38 G1 answer 5) | §6 |
| 6 | Earnings data | "(a) 'not modelled' / 'not available' unless a pinned free source shows per-year coverage; no bar, no synthetic dates." (#38 G1 answer 6) | §5, §6, §7 |
| 7 | Run ceiling | "(a) per-protocol reading of the 800 reference ceiling applies to pr-0.8; count stated in protocol, raised only by PO comment." (#38 G1 answer 7) | §8 |
| 8 | Baseline values | D-001…D-012 (v2) option A, research pr-0.8 baseline only; open sub-points "not decided" (#37 PO decisions comment). D-013 / D-014 OPEN, baseline = option A (no Short, no fundamental rule). | §2, §3 |
| 9 | Registry conflicts | C1–C4: M-xxx text unchanged, "superseded for baseline" note only (#37 G1 answer 3; PO clarification 1 on #37 for C1 / M-008; `01` §2 notes). | §2 |
| 10 | R0 tie-break | not applied (#37 G1 answer 5; issue #38 constraints). | everywhere |
| 11 | Version number | `pr-0.7` §0 item 12 reserved `pr-0.8` for #17 (A0.6e, not running). `pr-0.8` is used here (PM grooming of #38). If #17 runs it takes the next free number (`pr-0.9`). `pr-0.7` is not edited. | this file |

## pr-0.8 §1. Scope

- **In scope:** a spec v2 baseline configuration (§2), the implementation placeholders the engine needs (§3), a one-at-a-time variation grid (§4), metrics and benchmarks (§5), data, windows and missing-data rules (§6, §7), the run count and multiple-testing disclosure (§8), reading rules (§9), and the test list A0.11 must cover (§10).
- **Out of scope:** implementing rules or tests, any run (A0.11, #39); the U0-PIT snapshot build and pr-0.7 re-runs (A0.6m, #33); registering or deciding M-017…M-027 (A0.12, #40); any accepted threshold, default or Strategy Profile value; D-013 (Short), D-014 (fundamentals), D-015 (vendor); opening the 2018+ hold-out; paid data; fundamental screening (#21).
- **Not a full cross-product.** Spec §10: "каждый параметр меняется по одному, при остальных базовых. Полный перебор всех комбинаций не делается".
- `REFERENCE` in `research/src/apexres/config.py` (the `pr-0.3` anchor) is **not** the pr-0.8 baseline. Conflicts C5–C12 (`spec-v2-mapping.md` §2) are resolved for the pr-0.8 baseline by D-003, D-006…D-010, D-012 (v2); A0.11 adds a separate pr-0.8 baseline configuration and leaves the `pr-0.3` REFERENCE and earlier results unchanged.

## pr-0.8 §2. Baseline table

Baseline value = first value of the spec "Варианты" column (spec §0: "первое значение базовое, если не указано иное"), or the rule text where the spec gives no variants ("—"). Tags (exactly one per row):

- `ACCEPTED research-baseline (D-xxx v2, link)` — the rule is part of option A of that decision; link = #37 PO decisions comment 7554616871 unless another link is given.
- `PROPOSED (M-0xx, pending #40)` — used in the baseline per #38 G1 answer 2, labelled "APEX-PROPOSAL, pending #40".
- `not decided` — with the treatment from #38 G1 answer 3 (placeholder, §3) or answer 6 (earnings data).

"Model" column: `yes` = implemented and run; `data` = depends on data A0.11 must first show (§6.4); `no` = not modelled in the backtest.

| R-ID | Parameter key | Baseline value | Spec ref | Tag | Model |
|---|---|---|---|---|---|
| R1 | (no key) | Long only; new positions only in Bull; Short excluded | spec §1 R1 | `ACCEPTED research-baseline (D-012 v2)`; Short exclusion = D-013 (v2) option A, D-013 stays OPEN | yes |
| R2 | (no key; Trend Strength Filter not used) | Bull: Close(SPX) > SMA200 daily **and** > SMA200 weekly, closed bars; Bear: below both; Neutral: else; new entries only in Bull | spec §1 R2 | `ACCEPTED research-baseline (D-012 v2)` | yes |
| R30 | `regime_exit` | `tighten_2atr`: on SPX Bull → Neutral/Bear, trail of all positions tightens from 4 × ATR(15) to 2 × ATR(15); stop never lowered | spec §1 R30 | `PROPOSED (M-027, pending #40)` (D-012 v2: "R30 is decided in the M-027 follow-up (#40)") | yes |
| R3 | (no key) | US only, NYSE/NASDAQ single stocks, no ETFs | spec §2 R3 | `PROPOSED (M-024, pending #40)` | no: the population is fixed by the universe (§6.1); neither U0 nor U0-PIT is the R3 population |
| R23 | `liquidity`, `min_history_years` | `shares_1M`: SMA50(Volume) > 1,000,000 shares; history ≥ 2520 trading days (`min_history_years = 10`) | spec §2 R23 | `PROPOSED (M-021, pending #40)` | yes, as a point-in-time filter inside the universe (§6.1) |
| R32 | `price_adjustment` | `split_only` for ATH, breakouts, SMA, ATR, Donchian; dividends in returns separately; delisted stocks in the data; closed bars only | spec §2 R32 | `ACCEPTED research-baseline (D-006 v2)` | yes (dividend application: placeholder P8, §3) |
| R33 | `sector_filter` | `none` | spec §2 R33 | `PROPOSED (M-026, pending #40)` | yes (baseline needs no data) |
| R4 | (no key) | Close > max(High) over all history (absolute ATH); local resistance below an older ATH does not count | spec §3 R4 | `ACCEPTED research-baseline (D-003 v2)` | yes |
| R8 | `min_consolidation_days` | 126 (trading days from previous ATH to breakout); shorter only via Type 2; used in ranking | spec §3 R8 | `ACCEPTED research-baseline (D-002 v2)` | yes |
| R9 | `min_CLV` | 0.75; CLV = (Close − Low)/(High − Low) | spec §3 R9 | `ACCEPTED research-baseline (D-003 v2)` | yes |
| R24 | `mtf_filter` | `guide2025`: monthly Close > max(High) of prior calendar year; weekly Close > SMA50 and SMA200; daily Close > SMA50 and SMA200 | spec §3 R24 | `ACCEPTED research-baseline (D-001 v2)` for the monthly condition; weekly/daily part per #37 G1 answer 3 and [PO clarification 1](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554679602) (`01` §2 M-008 note) | yes |
| R25 | `history_window`, `max_dd_filter`, `rank_metric` | `5y`; 35% (max drawdown from peak over 5 years) and 5-year growth > 0; `r2_log` (R² of log(Close) regression over 5 years, positive slope) | spec §3 R25 | `ACCEPTED research-baseline (D-001 v2)` | yes |
| R26 | `rank_method`, `final_candidates` | `r2_consol`: score = mean of rank by R² (R25) and rank by consolidation duration (R8); `5–10` candidates; same order when R16 is full | spec §3 R26 | `PROPOSED (M-025, pending #40)` | yes (integer for "5–10": placeholder P9, §3) |
| R7 | (entry types) | Type 1 and Type 2 both active (see note 1); `pullback_sma200` off | spec §4 R7 | `ACCEPTED research-baseline (D-003 v2, D-004 v2, D-005 v2)` | yes |
| R10 | `signal_timeframe` | `D` (signals on daily candles; monthly and weekly for context) | spec §4 R10 | `ACCEPTED research-baseline (D-004 v2)` — see note 2 | yes |
| R11 | `entry_execution`, `buy_stop_valid_days` | `buy_stop_above_high`: buy-stop above High of the signal candle for the next session; gap above = fill at Open (fill = max(Open, trigger)); `buy_stop_valid_days = 1` | spec §4 R11 | `ACCEPTED research-baseline (D-007 v2)` (tick offset: placeholder P2) | yes |
| R12 | `max_gap_atr` | 1.0: skip if Open_next > Close_signal + 1 × ATR(15) | spec §4 R12 | `ACCEPTED research-baseline (D-007 v2)` ("R12 … is in the baseline"); proposal M-020 is not needed for the baseline | yes |
| R27 | `entry_signal`, `retest_window` | `retest_touch`: Type 1 = ATH break (R4, R8, R9), retest within `retest_window = 60` days with Low ≤ old_ATH + 1 × ATR(15), breakout signal Close_t > max(High_{t-20..t-1}), buy-stop; cancel if Close < old_ATH − 1 × ATR(15) | spec §4 R27 | `ACCEPTED research-baseline (D-003 v2, D-004 v2)` | yes |
| R28 | `t2_pause` | `pullback_sma20`: price above ATH; after the last high a day with Low ≤ SMA20; all closes since that high > SMA50; then breakout signal and buy-stop; also used for adds | spec §4 R28 | `ACCEPTED research-baseline (D-005 v2)` | yes |
| R13 | `stop_method`, `atr_mult`, `atr_period`, `trail_anchor`, `donchian_period` | `atr15x4`; 4; 15; `highest_close`; (20, used only by Donchian variants). Stop_0 = Entry − 4 × ATR(15); Stop_t = max(Stop_{t-1}, HighestClose_{entry..t} − 4 × ATR(15)); daily ATR; never lowered | spec §5 R13 | `ACCEPTED research-baseline (D-008 v2)` (ATR smoothing: placeholder P1) | yes |
| R17 | — | no row in spec; replaced by `trail_anchor` (R13) | spec §5 note | n/a | n/a |
| R18 | `exit_mode`, `second_break_window` | `hybrid`: while stop < average entry, exit on first touch (Low ≤ Stop, fill min(Open, Stop)); when stop ≥ average entry, exit on close at the second stop break within 20 days | spec §5 R18 | `ACCEPTED research-baseline (D-009 v2)` | yes |
| R19 | `sma_exit` | `SMA50`: exit at next session Open if daily Close < SMA50; parallel with R13/R18, earliest trigger wins | spec §5 R19 | `ACCEPTED research-baseline (D-009 v2)` | yes |
| R14 | `risk_per_trade` | 1% of equity | spec §6 R14 | `ACCEPTED research-baseline (D-011 v2)` | yes |
| R15 | `max_initial_position_pct` | 15%; R15a: sum of positions ≤ 100% of equity (no leverage). Shares = floor(min(0.01 × Equity/(Entry − Stop_0), 0.15 × Equity/Entry)) | spec §6 R15 | `ACCEPTED research-baseline (D-011 v2)` | yes |
| R16 | `max_open_risk` | 20%: OpenRisk = Σ max(0, AvgEntry_i − Stop_i) × Shares_i / Equity; above it new entries blocked, signals queued by R26; protected positions add no risk | spec §6 R16 | `ACCEPTED research-baseline (D-011 v2)` | yes |
| R20 | `add_condition` | `profit_1R`: add on a Type 2 signal (R28) when Close − AvgEntry ≥ 1R; all entry filters apply (R2, R5, R6, R12, R16) | spec §7 R20 | `ACCEPTED research-baseline (D-010 v2)` | yes (R5/R6 parts: `data`) |
| R21 | `add_size` | `full_1pct`: Shares_add = Equity × 1% / (Price_add − Stop_current); counted in R16 | spec §7 R21 | `ACCEPTED research-baseline (D-010 v2)` | yes |
| R22 | `max_position_pct_for_adds` | 25%: no adds when position value ≥ 25% of equity; no forced selling | spec §7 R22 | `ACCEPTED research-baseline (D-010 v2)` | yes |
| R5 | (no key) | entry and add forbidden if days_until_next_earnings < 14 (calendar); allowed at 14 | spec §8 R5 | `PROPOSED (M-017, pending #40)` | `data`: `not modelled` unless §6.4 coverage is shown |
| R6 | `post_earnings_min_wait` | 0 trading days; earnings reaction candle is not a signal; a new breakout above the earnings high is required | spec §8 R6 | `PROPOSED (M-018, pending #40)` | `data`: `not modelled` unless §6.4 coverage is shown |
| R29 | `earnings_open_positions` | `hold`: open positions held through earnings, normal stops; earnings-day gap losses counted separately | spec §8 R29 | `PROPOSED (M-019, pending #40)` | yes for `hold` (no action needed); the gap-loss metric is `data` (§5) |
| R31 | `mna_filter`, `history_source` | `full`; `ticker` | spec §8 R31 | `PROPOSED (M-022, pending #40)`; spec itself: "Backtest: не моделируется, пока нет данных о сделках" | no: `not modelled`; `history_source = ticker` is what the data already does |
| R34 | `sector_cap` | `none` | spec §9 R34 | `ACCEPTED research-baseline (D-011 v2)` ("No sector cap (R34)") | yes (baseline needs no data) |
| R35 | `routine` | `weekly_watchlist`: weekend scan, filters (R23–R25), ranking (R26), watchlist of 5–10; weekdays retest and signals on the watchlist (R27, R28), buy-stop, daily stop update for all positions | spec §9 R35 | `PROPOSED (M-023, pending #40)` | yes |

Notes:

1. **R7 baseline.** The R7 "Варианты" cell is "Тип 1 и Тип 2 раздельно и вместе; … `pullback_sma200` … выключен"; it names test arms, not a first value. Baseline = both types active, as in the spec's weekly flow ("ретест и сигнал Типа 1 или Типа 2 (R27, R28)") and D-003/D-004/D-005 (v2). Engineer reading, PO to confirm (§11 item 4).
2. **R10 tag.** D-004 (v2) option A defines the signal as Close_t > max(High_{t-20..t-1}) on daily bars, but does not cite R10 by name. Engineer mapping, PO to confirm (§11 item 5).
3. **Variant ATR in other rules.** R12, R27 and R30 state ATR(15) and 1 × / 2 × multiples explicitly. `atr_period` and `atr_mult` variants (R13) change the stop only; R12, R27, R30 keep ATR(15), 1 ×, 2 ×. Engineer reading, PO to confirm (§11 item 6).
4. **R16 queue.** "сигналы ждут в очереди по R26" is read as: on a day with several signals, orders are placed in R26 order until R16 or R15a blocks the next one; a blocked signal is not carried to a later day (R11: the next signal places a new order). Engineer reading, PO to confirm (§11 item 7).
5. **Delisting** (R32, spec §8 last paragraph): a position whose instrument data ends is closed at the last stored price ("позиция закрывается по последней цене"), reported, not repaired (§7).

## pr-0.8 §3. Implementation placeholders (not baselines)

Per #38 G1 answer 3: fixed, identical in every pr-0.8 run, listed here, **never reported as a baseline value** and labelled "implementation placeholder, not a baseline" in every manifest and results page. Each is a "not decided" item of a D-xxx (v2) or an engine need with no spec value. No placeholder is varied (none has spec variants).

| # | Item (source of "not decided") | Placeholder | Origin of the placeholder value |
|---|---|---|---|
| P1 | ATR smoothing (D-008 v2: "ATR smoothing method not decided") | Wilder | `REFERENCE atr_method="wilder"` (`pr-0.3` §3.12 S); #38 PM G1 Q3 option (a) |
| P2 | Buy-stop tick offset (D-007 v2: "Tick offset not decided") | none: trigger = High of the signal candle; fill = max(Open, trigger) plus `cm-0.1` entry slippage | #38 PM G1 Q3 option (a) |
| P3 | Per-campaign risk cap (D-010 v2, D-011 v2: not decided) | off | #38 PM G1 Q3 option (a) ("caps: off") |
| P4 | Daily new-risk cap (D-011 v2: not decided) | off | #38 PM G1 Q3 option (a) ("caps: off") |
| P5 | Support-level / structure exit (D-009 v2: not decided) | not modelled | #38 PM G1 Q3 option (a) |
| P6 | Base width, touches, range rule (D-002 v2: not decided) | not modelled | #38 PM G1 Q3 option (a) |
| P7 | `p1_move`, `p1_dur` (D-001 v2: "not decided (variants only)") | not used; no variant run either, because spec v2 gives no values for them (§4.4) | D-001 v2 |
| P8 | Dividend application to the equity curve in `split_only` (D-006 v2: "How dividends are applied to the equity curve is not specified") | price return only; no dividend credited; labelled "price return, dividends not credited" | `protocol.md` §5.5 `cm-0.1` corporate-actions row ("price-return only otherwise, and labelled so"). PO to confirm (§11 item 8) |
| P9 | Integer for "5–10" / "3–5" candidates (R26, R35; spec gives a range) | watchlist = top 10 by R26 score (variant `3–5`: top 5); fewer if fewer qualify | upper end of the spec range; engineer choice, PO to confirm (§11 item 9) |
| P10 | Bull Flag geometry (D-005 v2: not decided) | not modelled | D-005 v2 (R28 replaces it for the baseline) |
| P11 | Initial capital, calendar, rounding of shares | as in the existing engine; recorded in the manifest | `research/` engine, unchanged |

Not placeholders (decided): volume is not part of breakout confirmation (D-003 v2); no sector cap (D-011 v2); no Short (D-013 v2 option A); no fundamental rule (D-014 v2 option A).

## pr-0.8 §4. Variation grid (one at a time)

Each row changes **one** parameter from the baseline (§2) and keeps every other parameter at baseline. Values are copied from the spec "Варианты" cells. Column "Def":

- `S` — defined by spec text (a number or formula in the rule).
- `L` — engineer literal reading of the variant name (reading given in the row); `APEX-PROPOSAL`, PO confirms at G1 approval of this protocol (§11 item 10). If the PO rejects a reading, that variant is `U`.
- `U` — the spec names the variant but does not define it. Runs **only** after a PO comment defines it; otherwise reported as `not modelled (definition not stated in spec v2)`. Counted in the upper bound (§8).
- `N` — not modelled: needed data or definition is not available (§6.4); listed, not run, not counted.

### 4.1 Priority blocks (reported first; spec §10 "Первоочередные сравнения")

| Block | Rule | Parameter | Baseline | Variants (Def) | Runs |
|---|---|---|---|---|---|
| 1 | R13 | `stop_method` | `atr15x4` | `donchian20` (L: Stop_t = max(Stop_{t-1}, min(Low_{t-19..t})), never lowered); `max_of_both` (L: the higher of the ATR stop and the Donchian stop each day) | 2 |
| 2 | R27 | `entry_signal` | `retest_touch` | `pullback_hold` (U); `nth_signal(2)` (U); `nth_signal(3)` (U). Spec writes `nth_signal(2,3)`; counted as two values (upper bound) | 3 |
| 3 | R11 | `entry_execution` | `buy_stop_above_high` | `next_open` (L: market buy at the next session Open, R12 still applies); `close` (L: buy at the signal candle Close) | 2 |
| 3 | R11 | `buy_stop_valid_days` | 1 | 3 (S); 5 (S) | 2 |
| 4 | R20 | `add_condition` | `profit_1R` | `in_profit` (L: Close > AvgEntry); `protected` (L: Stop ≥ AvgEntry, the R20 "защищённая позиция" wording); `atr_step` (U) | 3 |
| 5 | R14 | `risk_per_trade` | 1% | 0.5% (S); 1.5% (S); 2% (S) | 3 |
| 6 | R35 | `routine` | `weekly_watchlist` | `daily_full` (L: scan, filters, ranking and signals every day over the whole eligible universe, no watchlist cap); `weekly_all` (L: weekly scan and filters, signals on all candidates that pass R23–R25, no 5–10 cap) | 2 |
| | | **Priority subtotal** | | | **17** |

### 4.2 Other parameters

| Rule | Parameter | Baseline | Variants (Def) | Runs |
|---|---|---|---|---|
| R30 | `regime_exit` | `tighten_2atr` | `none` (L: no tightening); `rebalance_mtf` (U) | 2 |
| R30 | trigger | SPX regime change (R2) | `stop_cluster` (L: tightening of R30 triggered when 3 position stops are hit within 10 trading days, instead of the SPX regime change) | 1 |
| R23 | `liquidity` | `shares_1M` | `shares_1M_rising` (U: "rising" not defined); `dollar_20M` (L: SMA50(Close × Volume) > $20,000,000) | 2 |
| R23 | `min_history_years` | 10 | 5 (S: ≥ 1260 trading days, same 252-day year as R23) | 1 |
| R32 | `price_adjustment` | `split_only` | `split_div` (S). Dividends then enter the prices; P8 no longer applies, so the comparison mixes signal basis and dividend crediting (stated in the result) | 1 |
| R33 | `sector_filter` | `none` | `top_half_rs126` (N); `rank_factor` (N): no point-in-time sector data (mapping §4) | 0 |
| R8 | `min_consolidation_days` | 126 | 63 (S); 252 (S) | 2 |
| R9 | `min_CLV` | 0.75 | 0.6 (S); 0.9 (S) | 2 |
| R24 | `mtf_filter` | `guide2025` | `routine_sma20` (L: baseline plus daily Close > SMA20, the M-008 form; mapping C1 marks this reading unverified); `sma200_only` (L: weekly and daily conditions reduced to Close > SMA200; monthly condition kept) | 2 |
| R25 | `history_window` | `5y` | `10y` (S) | 1 |
| R25 | `max_dd_filter` | 35% | 30% (S); 50% (S) | 2 |
| R25 | `rank_metric` | `r2_log` | `max_dd` (L: rank by smaller 5-year max drawdown); `sma_respect` (U) | 2 |
| R26 | `rank_method` | `r2_consol` | `r2_consol_clv` (L: mean of ranks by R², consolidation duration and breakout CLV); `lexicographic` (U: key order not stated) | 2 |
| R26 | `final_candidates` | `5–10` (P9: top 10) | `3–5` (S range; P9: top 5) | 1 |
| R7 | entry types | Type 1 + Type 2 | Type 1 only (S); Type 2 only (S). `pullback_sma200` (N: spec "выключен", no definition beyond the name) | 2 |
| R10 | `signal_timeframe` | `D` | `W` (L: breakout signal Close_t > max(High_{t-20..t-1}) on closed weekly bars; buy-stop for the next session) | 1 |
| R12 | `max_gap_atr` | 1.0 | `none` (S: no gap skip); 0.5 (S); 2.0 (S) | 3 |
| R27 | `retest_window` | 60 | 40 (S); 120 (S) | 2 |
| R28 | `t2_pause` | `pullback_sma20` | `time_10d` (U); `none` (L: Type 2 without the pullback condition: price above ATH, closes > SMA50 since the last high, then signal) | 2 |
| R13 | `atr_mult` | 4 | 5 (S); 6 (S) | 2 |
| R13 | `atr_period` | 15 | 14 (S); 20 (S) | 2 |
| R13 | `trail_anchor` | `highest_close` | `highest_high` (L: HighestHigh_{entry..t} − 4 × ATR(15)); `close` (L: Close_t − 4 × ATR(15)) | 2 |
| R13 | `donchian_period` | 20 | 10 (S); 55 (S). Inert under the baseline `atr15x4`, so run nested with `stop_method = donchian20` (engineer counting choice, §11 item 11) | 2 |
| R18 | `exit_mode` | `hybrid` | `first_touch` (L: first-touch rule at all times); `second_break` (L: second-break-on-close rule at all times) | 2 |
| R18 | `second_break_window` | 20 | 10 (S); 40 (S) | 2 |
| R19 | `sma_exit` | `SMA50` | `none` (S); `SMA20` (L: daily Close < SMA20); `SMA50_weekly` (L: closed weekly Close < weekly SMA50, exit at next session Open) | 3 |
| R15 | `max_initial_position_pct` | 15% | `none` (S; R15a still applies); 10% (S); 20% (S) | 3 |
| R16 | `max_open_risk` | 20% | 6% (S); 10% (S); `none` (S) | 3 |
| R21 | `add_size` | `full_1pct` | `half_pyramid` (U); `0.5pct` (L: Equity × 0.5% / (Price_add − Stop_current)) | 2 |
| R22 | `max_position_pct_for_adds` | 25% | `none` (S); 15% (S); 35% (S) | 3 |
| R34 | `sector_cap` | `none` | `40pct_value` (N); `3_positions` (N): no point-in-time sector data | 0 |
| R31 | `mna_filter`, `history_source` | `full`, `ticker` | `targets_only` (N), `none` (N), `predecessor` (N): no deal data (spec R31; mapping §4) | 0 |
| | **Other subtotal (29 parameters)** | | | **57** |

### 4.3 Earnings variants (conditional on §6.4)

| Rule | Parameter | Baseline | Variants (Def) | Runs |
|---|---|---|---|---|
| R6 | `post_earnings_min_wait` | 0 | 5 (S); 10 (S) | 2 if coverage is shown, else 0 (`not modelled`) |
| R29 | `earnings_open_positions` | `hold` | `exit_if_unprotected` (L: exit at the last close before the report if Stop < AvgEntry); `exit_all` (L: exit all positions at the last close before the report) | 2 if coverage is shown, else 0 (`not modelled`) |
| R5 | (no variants) | blackout < 14 days | — | 0 (baseline component) |

### 4.4 Not varied

- R1, R2, R3, R4, R15a, R5: spec gives no variants ("—"; R2: "Trend Strength Filter автора — формула закрыта, не используется").
- `p1_move`, `p1_dur` (D-001 v2 "variants only"): spec v2 has no values; the `pr-0.3` grid values are `APEX-PROPOSAL (no source value)` and not a spec v2 or PO value, so no variant is run (§11 item 12).
- Placeholders P1–P11 (§3).

## pr-0.8 §5. Metrics and benchmarks

Every run reports the spec §10 metrics, net of `cm-0.1` costs (§5.5, unchanged: commission, half-spread, entry slippage, stop slippage; stop fills on gaps at min(Open, Stop) as spec §10 and R18), over each reporting window (§6.3). Definitions are `APEX-PROPOSAL` (engineer wording of the spec §10 list); numbers marked "(engine)" are the existing `research/src/apexres/metrics.py` conventions used in the U0 results.

| Metric (spec §10) | Definition |
|---|---|
| CAGR | (Equity_end / Equity_start)^(1/years) − 1; years = trading days / 252 (engine) |
| Max drawdown and duration | largest peak-to-trough fall of daily equity; duration = trading days from that peak to the first close at or above it (reported as "not recovered" with the days to window end if it never recovers) |
| MAR | CAGR / |MaxDD| over the same window |
| Sharpe | annualised mean daily return / annualised standard deviation of daily returns; risk-free rate 0; 252 days (engine, as in U0 results `results/README.md` §3) |
| Win rate | share of closed positions with net P&L > 0. Position = initial entry plus all adds until full exit |
| Average win / loss in R | mean net P&L of winning / losing positions divided by the position's initial risk amount (Entry − Stop_0) × initial shares; also reported per leg |
| Holding period | mean and median trading days and calendar months from first fill to full exit; shown next to the author's 12–18 months (descriptive) |
| Stops followed by trend continuation | share of stop exits (R13/R18, not R19 SMA exits) after which Close exceeds the position's highest close within 20 and within 60 trading days (horizons copied from `protocol.md` §5.1, `APEX-PROPOSAL (no source value)`) |
| Earnings-gap losses | sum and count of losses on positions held through a report, measured from the close before the report to the close of the reaction candle, in R and in % of equity. **`not available`** unless §6.4 coverage is shown; never estimated or filled |
| Capital utilisation and positions | mean of daily gross position value / equity; mean and maximum number of open positions; mean OpenRisk (R16) |
| Trades per year | initial entries per calendar year (adds reported separately) |

**Benchmarks** (same window, same calendar):

1. S&P 500 total return, `^SP500TR`, buy-and-hold (spec §10 "S&P 500 с реинвестированием дивидендов"; `protocol.md` §4.1 benchmark 1).
2. Equal-weight buy-and-hold of the same universe arm (U0-PIT: members priced at each date, as `pr-0.7` §7; U0: as in the U0 runs; `protocol.md` §4.1 benchmark 2).

`^GSPC` (S&P 500 price index) is the SPX series for R2 and R30 regime states; it is not a performance benchmark here. For CAGR, MaxDD, MAR and Sharpe the report shows the strategy value, each benchmark value and the difference. The strategy under P8 is price return while `^SP500TR` is total return; every comparison states this.

## pr-0.8 §6. Data, windows and labels

### 6.1 Universe arms (#38 G1 answer 1)

| Arm | Use | Data | Label |
|---|---|---|---|
| **U0-PIT** (`pr-0.7` §2, built by A0.6m #33) | baseline + every variant of §4 | S&P 500 membership by date (M3 primary, M5 cross-check), Yahoo/`yfinance` prices, stored bars ≤ 2017-12-31 | U0-PIT label string; "survivorship-reduced, not survivorship-free" (D-018) |
| **U0** (snapshot `snap-20261201-aaa4b532`, 903 tickers, current S&P 500 + S&P 400) | baseline only, as reference | existing snapshot | "optimistic, survivorship-biased" (D-017 caveat (a)) |

- A0.11 runs **wait for #33 (A0.6m)** to be merged and its U0-PIT snapshot frozen (#38 G1 answer 1). The `pr-0.7` per-year coverage table (`pr-0.7` §5) is attached to every U0-PIT result.
- **R3/R23 not covered.** Neither universe is the R3/R23 population (all NYSE/NASDAQ common stocks, SMA50 volume > 1M, ≥ 10 years of history, delisted names included). U0 is current index members; U0-PIT is S&P 500 members by date. R23 is applied as a point-in-time filter inside each arm; the R3 population itself is not tested. Every result states this.
- Spec §10 requires delisted names; U0-PIT is survivorship-reduced only (`pr-0.7` §4 remaining-bias caveat); U0 has none.

### 6.2 Periods (as `protocol.md` §4.2)

| Period | Dates | Use |
|---|---|---|
| Warm-up | data start (target 1990-01) → 1999-12 | indicators, ATH history, R23 10-year history, R25 5-year window; no signals scored |
| Development | 2000-01 → 2017-12 | all pr-0.8 runs |
| Hold-out | 2018-01 → | **closed**; not opened by pr-0.8 or A0.11 (#38 G1 answer 5). Bars after 2017-12-31 are discarded on read (`pr-0.7` §2) |

**Limitation (#38 G1 answer 5).** Spec §10 asks for at least 20 years covering 2008, 2020 and 2022. The development window is 18 years and covers the 2000–02 and 2008–09 bear markets only; **2020 and 2022 are not tested**. Opening the hold-out needs a PO decision (Gate 7 or later).

### 6.3 Reporting windows (no extra runs)

Spec §10 "Разбиение" asks for a first-half / second-half split and walk-forward. pr-0.8 selects nothing; each run's daily equity and trade list is cut into windows and the §5 metrics are reported per window:

- full development period 2000-01..2017-12;
- halves 2000-01..2008-12 and 2009-01..2017-12 (`APEX-PROPOSAL`: equal 9-year halves);
- the five 2-year Daily folds of `protocol.md` §4.3 (2008–09, 2010–11, 2012–13, 2014–15, 2016–17).

Windows re-use the same runs and add none (`protocol.md` §3.11).

### 6.4 Earnings dates (#38 G1 answer 6)

- Historical earnings dates have no free source with stated coverage (`not stated publicly`; candidates yfinance `get_earnings_dates` and SEC EDGAR 8-K Item 2.02, `spec-v2-mapping.md` §4, unverified).
- A0.11 first produces a **coverage report**: source pinned (version or commit, hash of stored responses), per calendar year of the development window the share of priced members with at least one dated report, and how delisted names are covered. **No coverage bar** decides anything; the report goes to the PO.
- Until the PO accepts a pinned source on that report: R5 and R6 are `not modelled`, R29 runs as `hold` only, the earnings-gap metric is `not available`, and §4.3 variants are not run. No synthetic or estimated dates, no carry-forward of a report schedule.

## pr-0.8 §7. Missing, stale and invalid data (fail closed)

All rules from `protocol.md` §7.3 and `pr-0.7` §3–§4 apply unchanged. In addition:

| Case | Behaviour |
|---|---|
| Symbol without history (`no_data`, `starts_after`) at a date | not eligible at that date; listed with reason in the manifest; never filled |
| History shorter than R23 (2520 trading days; 1260 for the 5-year variant) | not eligible until it has the history (rule, not a data fault) |
| Delisted name / data ends while a position is open | position closed at the last stored price (spec R32 / §8); reported per trade with reason "data end"; no synthetic bars |
| Earnings dates unavailable | §6.4: rules `not modelled`, metric `not available`; never estimated |
| Bar dated after 2017-12-31 | discarded on read; never stored, loaded or used (hold-out closed) |
| Stale or invalid bar (`protocol.md` §7.3) | dependent indicators `unknown`; `unknown` never passes a filter, so no signal, no add; open positions keep their last valid stop |
| Missing `^GSPC` bar or incomplete weekly SPX bar | regime `unknown` → treated as not Bull: no new entries (R2 fail-closed); R30 does not fire on `unknown` |
| Missing benchmark data (`^SP500TR`) | the run's benchmark comparison is reported `not available` with source and reason; no proxy is substituted silently |
| Provider or snapshot error, hash mismatch | build or run stops (`pr-0.7` §3); no mock or synthetic fallback |

## pr-0.8 §8. Run count and multiple testing

**Counting method** (as `pr-0.3` §3.11 and `pr-0.7` §6): a run = one configuration × one data mode × one cost multiplier over the development period; per arm, runs = 1 baseline + Σ over varied parameters of (number of spec values − 1). Windows (§6.3) add no runs. The total is an **upper bound**: `U` variants are counted although they run only after a PO definition.

| Arm | Baseline | Priority variants (§4.1) | Other variants (§4.2) | Earnings variants (§4.3) | Runs |
|---|---|---|---|---|---|
| U0-PIT | 1 | 17 | 57 | 0 (4 if §6.4 coverage is accepted) | **75** (79) |
| U0 | 1 | — | — | — | **1** |
| **Total** | | | | | **76** (80) |

- Of the 74 U0-PIT variants, 10 are `U` (§4: `pullback_hold`, `nth_signal(2)`, `nth_signal(3)`, `atr_step`, `rebalance_mtf`, `shares_1M_rising`, `sma_respect`, `lexicographic`, `time_10d`, `half_pyramid`). Without PO definitions the U0-PIT count is 65 (69 with earnings), total 66 (70).
- `N` variants (8 values: `top_half_rs126`, `rank_factor`, `40pct_value`, `3_positions`, `targets_only`, `none` (M&A), `predecessor`, `pullback_sma200`) are listed and not counted.
- **Ceiling (#38 G1 answer 7):** the 800 reference ceiling of `pr-0.3` §3.11 is read per protocol for pr-0.8; 80 ≤ 800. The count is raised only by a PO comment and a protocol revision before the extra runs; never silently.
- Not included (each needs a PO comment): a reproducibility re-run of the baseline (`pr-0.3` block H), cost-sensitivity runs at 0× / 2× (`pr-0.3` block K), any combination of two changed parameters, any hold-out run.

**Multiple-testing disclosure** (stated in every A0.11 result): 36 parameters varied (38 with earnings), 74 variants (78) plus 1 baseline on U0-PIT and 1 baseline on U0; 11 metric rows of §5 (several rows report more than one figure, e.g. two continuation horizons, win and loss, mean and maximum positions) per run, each in 8 reporting windows (§6.3) and against 2 benchmarks. No significance claim, no deflated-Sharpe adjustment claimed, no "best" variant; verdicts are descriptive only (§9).

## pr-0.8 §9. Reading and reporting rules

- Results go to `docs/parameter-research/results/a0.11/` (README first, then tables); the six priority blocks (§4.1) come first, then §4.2 in rule order, then §4.3 if run, then the list of `N` and undefined `U` variants with reason.
- Each variant row shows: the §5 metrics, the difference from the U0-PIT baseline, the sign of that difference in each of the 8 windows, and the trade count. A variant with fewer trades than the baseline shows both counts.
- **Descriptive verdicts only:** "higher / lower than baseline in k of 8 windows". No variant is called better, recommended or a default; no threshold or Strategy Profile value is derived (`00` §0.1).
- The U0 baseline is shown next to the U0-PIT baseline with both label strings; the difference is described as survivorship and universe confound, not as an effect of a rule (`pr-0.7` §7 wording).
- Every page lists placeholders P1–P11 (§3) and the PROPOSED rules in the baseline with "APEX-PROPOSAL, pending #40".
- Manifest per run: protocol `pr-0.8` revision, configuration hash, arm, snapshot id, cost model `cm-0.1`, placeholders, code version, seeds (`protocol.md` §6.2).

## pr-0.8 §10. Test list for A0.11 (not implemented here)

A0.11 implements tests with synthetic data for each case below (`04` §2 groups: Data, 4PS, Risk, Backtest; normal, boundary, missing, stale, invalid). Source: `05` A0.11 and the "Required golden fixtures" lines of D-001…D-012 (v2).

| # | Case | Rule | Group |
|---|---|---|---|
| 1 | ATH vs stale ATH: local high below an older ATH does not count; ATH made today | R4 | 4PS |
| 2 | CLV exactly 0.75 passes, 0.7499 fails; High = Low (zero range) is `invalid`, not pass | R9 | 4PS |
| 3 | `consolidation_days` 125 fails, 126 passes; no previous ATH (new listing) | R8 | 4PS |
| 4 | Retest on day 60 counts, day 61 does not; invalidation on Close just below old_ATH − 1 × ATR(15); signal after invalidation ignored; breakout without retest gives no entry | R27 | 4PS |
| 5 | Buy-stop fill = max(Open, trigger); gap above trigger fills at Open; no touch → order cancelled after 1 day (and after 3 / 5 for variants) | R11 | Backtest |
| 6 | Gap skip: Open_next exactly Close_signal + 1 × ATR(15) is allowed, above it skipped | R12 | Backtest |
| 7 | Hybrid exit: first touch (Low ≤ Stop, fill min(Open, Stop)) while stop < average entry; second break on close within 20 days once stop ≥ average entry; second break on day 20 vs 21 | R18 | Risk |
| 8 | SMA50 exit: Close < SMA50 with stop untouched exits at next Open | R19 | Risk |
| 9 | Stop: rising ATR after entry; highest close updates; stop never lowered; gap through stop fills at Open | R13 | Risk |
| 10 | Regime tightening 4 → 2 × ATR(15) on Bull → Neutral/Bear; stop not lowered; SPX above daily but below weekly SMA200 = Neutral; incomplete weekly bar not used; exact equality | R2, R30 | Risk |
| 11 | OpenRisk 19.99 / 20.00 / 20.01%; protected position adds no risk; 15% cap binds vs 1% risk binds | R15, R16 | Risk |
| 12 | Add at profit 0.99R (no) / 1.00R (yes); add with ATR growth after entry | R20 | Risk |
| 13 | Add limit: position at 24.9% (add allowed) / 25% (no add) | R22 | Risk |
| 14 | Earnings blackout: 13 calendar days → blocked, 14 → allowed; missing earnings date → `not modelled`, never treated as "no report" | R5 | Data |
| 15 | Split-only basis: 2:1 split and reverse split create no false ATH, breakout or stop | R32 | Data |
| 16 | Type 2: pullback with a close below SMA50 (no signal); no SMA20 touch; repeated pullbacks | R28 | 4PS |
| 17 | R25: drawdown exactly 35% / just over; flat 5-year growth; < 5 years history; R² perfect vs noisy | R25 | 4PS |
| 18 | Missing / stale / invalid bars, delisted name with open position, bar after 2017-12-31 discarded (§7) | R32, §7 | Data |

Note: `05` A0.11 describes the hybrid exit as "first touch пока стоп ≥ avg entry"; spec R18 and D-009 (v2) say first touch **while stop < average entry**. Case 7 follows R18 / D-009 (v2); the `05` wording is outside this task's file scope (§11 item 13).

## pr-0.8 §11. Open items for PO (G1)

A0.11 starts only after the PO approves this protocol (comment on #38). Each item has a recommended option.

| # | Item | Options | Recommended |
|---|---|---|---|
| 1 | Approve pr-0.8 as written | (a) approve; (b) approve with edits (new revision) | (a) |
| 2 | `U` variants (10, §8) | (a) PO supplies definitions before A0.11; undefined ones are reported `not modelled`; (b) drop them from the grid now | (a); the run count already includes them as upper bound |
| 3 | `nth_signal(2,3)` counting | (a) two values n = 2 and n = 3; (b) one value | (a) (upper bound) |
| 4 | R7 baseline = Type 1 + Type 2 both active (§2 note 1) | (a) confirm; (b) baseline = one type | (a) |
| 5 | R10 tagged under D-004 (v2) (§2 note 2) | (a) confirm; (b) treat R10 as `not decided` with `D` as placeholder | (a) |
| 6 | `atr_period` / `atr_mult` variants change the R13 stop only; R12, R27, R30 keep ATR(15) (§2 note 3) | (a) confirm; (b) variants also change R12/R27/R30 | (a): those rules state ATR(15) explicitly |
| 7 | R16 queue reading (§2 note 4) | (a) same-day R26 order, no carry-over; (b) queued signals carried until filled or invalid | (a): R11 one-day validity |
| 8 | P8 dividend application in `split_only` | (a) price return, labelled (`cm-0.1`); (b) credit cash dividends on ex-date | (a): existing protocol rule, no new number |
| 9 | P9 integer for "5–10" / "3–5" | (a) top 10 / top 5; (b) other integer chosen by PO | (a) |
| 10 | `L` readings of variant names (§4) | (a) confirm all; (b) edit named rows | (a) |
| 11 | `donchian_period` nested under `stop_method = donchian20` (+2 runs) | (a) nested; (b) not run (inert under baseline) | (a) |
| 12 | `p1_move` / `p1_dur` variants | (a) not run in pr-0.8 (no spec values); (b) PO gives values | (a) |
| 13 | `05` A0.11 hybrid-exit wording conflicts with R18 / D-009 (v2) | (a) A0.11 follows D-009 (v2); `05` corrected in a separate docs task; (b) other | (a) |
| 14 | Earnings coverage report (§6.4) | (a) A0.11 reports coverage first, PO decides on use; (b) skip earnings entirely | (a) (#38 G1 answer 6) |
| 15 | Extra runs not in the count (block H reproducibility, block K costs) | (a) none; (b) add H (+1 per arm) and/or K (+2 per arm) | (a); add only by PO comment |

## pr-0.8 §12. Change log

| Revision | Date | Change |
|---|---|---|
| 1 | 2026-12-09 | First draft (A0.10, #38) applying #38 G1 answers 1–7 and D-001…D-014 (v2). Version note: `pr-0.7` §0 item 12 reserved `pr-0.8` for #17 (A0.6e); this file uses `pr-0.8`, and #17, if it runs, takes the next free number (`pr-0.9`). |
