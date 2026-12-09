# PO strategy spec v2 — mapping to the registry and research config (A0.8, issue #34)

**Task:** A0.8. **Type:** research. **Prepared:** 2026-12-09.

Source: SRC-30, `docs/source-research/sources/po-strategy-spec-v2.md` (Russian, R0–R35, dated 2026-12-09,
sha256 `88200600ba15b8fcf1dddd6d5c980289ec3b65b314c72ae205830ae93c396528`).

## 0. Status and reading rules

- **Everything quoted from spec v2 is a PO proposal, not an accepted decision** (`00` §0.1, §0.3). This file changes
  no M-xxx / D-xxx status. Statuses in column 4 are copied from `01` §2 and `06` as they are today (`06`: D-001…D-014
  are all OPEN). Statuses change only through PO `Decision D-00X: …` comments recorded in A0.9.
- **Timestamps** (e.g. "«Guide 2025» 7:38") are copied from spec v2 as given. **Not cross-checked: Whisper
  transcripts (`research/data/transcripts/`, local-only) are absent.** Per the PO G1 answer on issue #34, video refs
  inside spec v2 are PO-verified. Where a spec video title maps unambiguously to a README §1 row, the SRC ID is added in
  brackets; otherwise the title is left as is. Title map: «Guide 2025» = SRC-15; «Scan Weekly» = SRC-16; «30%» =
  SRC-17; «Analyzing 50 000» = SRC-19; «Routine» ("My Investing Routine") = SRC-22; «5 Simple Steps» = SRC-08;
  Blueprint PDF = SRC-04; интервью (Karen Newton) = SRC-14; Donchian Breakout Signals script = SRC-26 (attribution
  unconfirmed in README). Not mapped (ambiguous or not in README §1): «2-Step» (two versions: SRC-12 / SRC-13),
  «Toolkit», «videoplayback», «Видео-конспект», Trailing Stoploss script, "I Tried Hundreds…" article, Medium
  article, newsletters.
- **Spec v2 R0 tie-break** (quoted, not applied): "Если автор в разных источниках говорит по-разному, все его
  варианты идут в backtesting как равноправные. Базовым берётся вариант, который автор сам называет
  предпочтительным; если он этого не говорит — самый поздний по дате." The engineer chooses no baseline.
- **PO priority (G1 answer 4, issue #34):** spec v2 has priority. Each CONFLICT below is marked
  "PO priority: spec v2 baseline". This is a PO instruction about which text wins on conflict; it does not change any
  status. A0.9 records the decisions.
- Column "baseline vs variants": spec v2 first value in the "Варианты" column is the baseline unless stated; "—" means
  the spec gives no variants.
- REFERENCE = `research/src/apexres/config.py` `REFERENCE` dict (lines 10–31). It is the research reference
  configuration, not an accepted rule.
- Verdicts: `same` (consistent), `refines` (adds a number or detail, no contradiction), `CONFLICT`, `new` (no home in
  M/D).
- Spec observations (noted here only; spec is not edited): §0 says "35 правил" while R1…R35 without R17 gives 34 rule
  IDs plus sub-rule R15a; R17 is absent (see table).

## 1. Mapping table

Source refs are copied verbatim from spec v2 (column 7). "Spec value" is a short paraphrase in English with the
Russian rule name where needed.

| R-ID | Spec v2 value (PO proposal) | Baseline vs variants | Registry match and current status | REFERENCE key and value | Verdict | Spec v2 source ref |
|---|---|---|---|---|---|---|
| R0 | Author-conflict tie-break: all author variants go into the backtest; baseline = author's preferred, else the latest | meta-rule | none (process rule; cited in A0.9) | none | new | — |
| R1 | Long only; Bull = buy strongest, Bear/Neutral = no new positions; Short excluded | — | M-016 SOURCE-PARTIAL (reverse rules, short mirror disabled by default); D-013 OPEN | none | refines | Blueprint PDF, шаг 1 [SRC-04] |
| R2 | Bull: Close(SPX) > SMA200 daily **and** > SMA200 weekly, closed bars; Bear: below both; Neutral: else; new entries only in Bull | baseline = filter on; Trend Strength Filter "формула закрыта, не используется" | D-012 OPEN (neutral/bear policy) | `regime="none"`, `breadth_x=50`, `pyhl=False` | CONFLICT (C7) | «My Investing Routine» 8:15–8:56 [SRC-22]; интервью 18:00 [SRC-14] |
| R30 | On SPX Bull → Neutral/Bear, trailing of all positions tightens 4 × ATR(15) → 2 × ATR(15); stop never lowered | `regime_exit = tighten_2atr / none / rebalance_mtf`; trigger `stop_cluster` = 3 stops in 10 days | no home (D-012 covers entries only) → APEX-PROPOSAL M-027 | none | new | Интервью 24:13 («подтягиваю стопы») [SRC-14] |
| R3 | US only: NYSE, NASDAQ; single stocks, no ETFs | — | no home → APEX-PROPOSAL M-024 | none (U0 universe is data-defined, `00` §12.1; not a config key) | new | Blueprint PDF; «Routine» 1:59 [SRC-04, SRC-22] |
| R23 | SMA50(Volume) > 1 000 000 shares **and** history ≥ 2520 trading days (10 years) | `liquidity = shares_1M / shares_1M_rising / dollar_20M`; `min_history_years = 10 / 5` | no home → APEX-PROPOSAL M-021 | `hist_years=10` (calendar years); U0 eligibility also uses mean volume of last 50 bars > 1e6 and close > SMA200 (`daily.py` `eligibility`) | refines (U0 close > SMA200 not in R23) | «2-Step» 2:50; «Guide 2025» 5:12 [SRC-15] |
| R32 | ATH, breakouts, SMA, ATR, Donchian on split-adjusted-only prices; dividends in returns separately; delisted stocks must be in the data | `price_adjustment = split_only / split_div` | D-006 OPEN (adjusted vs unadjusted basis); D-017/D-018 data (referenced only) | `mode="split+dividend"` | CONFLICT (C9) | — |
| R33 | No sector filter; sector strength selected through R24 | `sector_filter = none / top_half_rs126 / rank_factor` | no home → APEX-PROPOSAL M-026 | none | new | Интервью 3:24; «Guide 2025» 4:12 [SRC-14, SRC-15] |
| R4 | Break of the absolute all-time high only: Close > max(High) over all history; breaking local resistance below an older ATH does not count | — | M-001…M-005 SOURCE-CONFIRMED (monthly 4PS phases); D-003 OPEN | `ath=False` (ATH requirement off; `basis="close"`, monthly base breakout) | CONFLICT (C4, C6) | Видео-конспект; «Scan Weekly» 5:41; «Guide 2025» 2:51 [SRC-16, SRC-15] |
| R8 | consolidation_days (trading days from previous ATH to breakout) ≥ 126; shorter only via Type 2; used in ranking | `min_consolidation_days = 126 / 63 / 252` | M-003 SOURCE-CONFIRMED; D-002 OPEN (min duration, width, touches) | `base_n=6` (months), `base_width=35` (%) | CONFLICT (C4; no width criterion in spec) | «Analyzing 50 000» 5:49; «videoplayback» 3:01 [SRC-19] |
| R9 | Breakout candle CLV = (Close − Low)/(High − Low) ≥ 0.75 | `min_CLV = 0.75 / 0.6 / 0.9` | D-003 OPEN (breakout confirmation); no M home | `strength=None` (monthly-bar close location; `monthly.py`); not the daily candle | refines | «Scan Weekly» 5:21 [SRC-16] |
| R24 | Monthly: Close > max(High) of prior calendar year. Weekly: Close > SMA50 and SMA200. Daily: Close > SMA50 and SMA200 | `mtf_filter = guide2025 / routine_sma20 / sma200_only` | M-007 SOURCE-CONFIRMED (weekly > SMA50, SMA200); M-008 SOURCE-CONFIRMED (daily > SMA20, SMA50, SMA200) | none (checklist in `daily.py` `checklist` implements M-007/M-008) | CONFLICT (C1; weekly same as M-007) | «Guide 2025» 5:58; «Routine» 12:03 [SRC-15, SRC-22] |
| R25 | Filter: max drawdown from peak over 5 years ≤ 35% and 5-year growth > 0. Ranking: R² of regression of log(Close) over 5 years, positive slope | `history_window = 5y / 10y`; `max_dd_filter = 35% / 30% / 50%`; `rank_metric = r2_log / max_dd / sma_respect` | D-001 OPEN (Phase 1 measurable definition) | `p1_dd=35`, `p1_r2=None`, `hist_years=10`, `p1_move=50`, `p1_dur=12` (monthly P1 proxy) | refines | «30%» 12:30, 15:52; «videoplayback» 5:17 [SRC-17] |
| R26 | Score = mean of rank by R² (R25) and rank by consolidation duration (R8); pick 5–10 candidates; same order when the R16 risk limit is full | `rank_method = r2_consol / r2_consol_clv / lexicographic`; `final_candidates = 5–10 / 3–5` | no home → APEX-PROPOSAL M-025 | none | new | «Scan Weekly» 11:00–12:41; «Guide 2025» 6:55 [SRC-16, SRC-15] |
| R7 | Two entry types: Type 1 breakout from long consolidation to ATH; Type 2 breakout after a pullback in an existing trend | Type 1 and 2 separately and together; `pullback_sma200` third type, off | M-004 / M-006 SOURCE-CONFIRMED (breakout, no entry on unconfirmed Phase 3); M-010 SOURCE-CONFIRMED / PARTIAL; D-004, D-005 OPEN | none | refines | «5 Simple Steps»; рассылки (continuation pattern) [SRC-08] |
| R10 | Signals on daily candles; monthly and weekly for context | `signal_timeframe = D / W` | M-001, M-007, M-008 (monthly precedes weekly/daily confirmation, `01` §1) | `cadence="daily"` (stop cadence only) | refines | TradingView-разборы; «Analyzing 50 000» 7:12 [SRC-19] |
| R11 | Buy-stop a few cents above High of signal candle for next session; gap above level = fill at Open; order valid 1 trading day, then cancelled (validity is a hypothesis) | `entry_execution = buy_stop_above_high / next_open / close`; `buy_stop_valid_days = 1 / 3 / 5` | M-009 SOURCE-CONFIRMED (entry above high of confirming bar); D-007 OPEN | `fill="stop"` (same), `expiry=10` | CONFLICT (C10, REFERENCE expiry only; M-009 same) | «30%» 20:02 [SRC-17] |
| R12 | Skip if Open_next > Close_signal + 1 × ATR(15) | `max_gap_atr = 1.0 / none / 0.5 / 2.0` | no home (D-007 lists "gap handling" as undecided) → APEX-PROPOSAL M-020 | none | new | Рассылки |
| R27 | Type 1: (1) ATH break per R4, R8, R9; (2) retest within 60 days: Low ≤ old_ATH + 1 × ATR(15); (3) breakout signal; (4) buy-stop. Cancel: Close < old_ATH − 1 × ATR(15) | `entry_signal = retest_touch / pullback_hold / nth_signal(2,3)`; `retest_window = 60 / 40 / 120` | M-006 SOURCE-CONFIRMED (no entry on unconfirmed Phase 3); D-003, D-004 OPEN (retest, invalidation) | `invalid="base_high"` (alt `midpoint`), `closes=1`, `sig_count=1` | refines (M-006 not contradicted; see C4) | «Guide 2025» 7:19 [SRC-15] |
| R28 | Type 2: price above ATH; after the last high a day with Low ≤ SMA20; all closes since that high above SMA50; then breakout signal and buy-stop. Also used for adds (R20) | `t2_pause = pullback_sma20 / time_10d / none` | M-010 SOURCE-CONFIRMED / PARTIAL (Bull Flag, geometry pending); D-005 OPEN | `pole_len=10`, `pole_gain=10`, `retr=50`, `flag_dur=10`, `flag_vol=None` (Bull Flag F-block) | CONFLICT (C3) | TradingView-разборы; «videoplayback» 5:17 |
| R13 | Initial stop and trail: Stop_t = max(Stop_{t-1}, HighestClose − 4 × ATR(15)), Stop_0 = Entry − 4 × ATR(15); daily ATR; stop never lowered | `stop_method = atr15x4 / donchian20 / max_of_both`; `atr_mult = 4 / 5 / 6`; `atr_period = 15 / 14 / 20`; `trail_anchor = highest_close / highest_high / close`; `donchian_period = 20 / 10 / 55` | M-011 SOURCE-CONFIRMED (ATR stop); M-012 SOURCE-PARTIAL (ATR(5) × 2–4); D-008 OPEN | `atr_period=7`, `atr_mult=4`, `atr_method="wilder"`, `cadence="daily"`, `trail_ref="close"` | CONFLICT (C2, C5) | «Guide 2025» 7:38; «videoplayback» 8:24; индикатор Sublime Trailing Stoploss; «5 Simple Steps» [SRC-15, SRC-08] |
| R17 | **No row in spec v2.** The trailing-anchor rule R17 is replaced by parameter `trail_anchor` (spec §5 note: "правило привязки трейлинга R17 заменено параметром `trail_anchor`") | see R13 | see R13 | `trail_ref` (see R13) | n/a (absent) | spec §5 note |
| R18 | While stop < average entry: first-touch exit (if Low ≤ Stop, fill at min(Open, Stop)). When stop ≥ average entry: exit on close at the second stop break within 20 days | `exit_mode = hybrid / first_touch / second_break`; `second_break_window = 20 / 10 / 40` | D-009 OPEN (exit hierarchy); M-011 | `trigger="close"` (alt `intraday`), `exit_model=1` | CONFLICT (C11) | «5 Simple Steps» («tagged»); «30%» 21:18, 23:57 [SRC-08, SRC-17] |
| R19 | Exit at next session open if daily Close < SMA50; runs in parallel with R13 and R18 | `sma_exit = SMA50 / none / SMA20 / SMA50_weekly` | M-013 SOURCE-CONFIRMED (daily SMA50 breach exit); D-009 OPEN | `sma_closes=1`, `exit_model=1` (ATR only; model 4 = ATR + SMA, model 2 = SMA only) | CONFLICT (C12, REFERENCE only; M-013 same) | Статья Sublime о скользящих средних; «5 Simple Steps» [SRC-08] |
| R14 | Risk 1% of equity per trade (author's cap 2%) | `risk_per_trade = 1% / 0.5% / 1.5% / 2%` | M-014 SOURCE-CONFIRMED / AMBIGUOUS (0.5–2% per position); D-011 OPEN | `leg_risk=1.0` (%) | same | «5 Simple Steps»; «Guide 2025» 7:59; «30%» 24:23 (сам предпочитает около 0,5%) [SRC-08, SRC-15, SRC-17] |
| R15 | Initial position ≤ 15% of equity. R15a: sum of all positions ≤ 100% of equity | `max_initial_position_pct = 15% / none / 10% / 20%` | D-011 OPEN (per-name caps); `tasks.md`: leverage off by default (R15a consistent) | none | refines | — |
| R16 | OpenRisk ≤ 20% (formula in spec §6); above it new entries blocked, signals wait in queue by R26; protected positions (stop above entry) add no risk | `max_open_risk = 20% / 6% / 10% / none` | M-014 SOURCE-CONFIRMED / AMBIGUOUS; D-011 OPEN | `port_risk=20.0`, `camp_risk=2.0`, `daily_risk=4.0` | refines (20% same; protected-position exclusion new) | «5 Simple Steps»; «Guide 2025» 7:59 [SRC-08, SRC-15] |
| R20 | Add on Type 2 signal (R28) to a held stock if Close − AvgEntry ≥ 1R; add only to protected positions; all entry filters apply (R2, R5, R6, R12, R16) | `add_condition = profit_1R / in_profit / protected / atr_step` | M-015 SOURCE-CONFIRMED (new risk-sized leg to winner); D-010 OPEN | `addon="none"` (alt `target`, `flag`) | CONFLICT (C8) | «Guide 2025» 8:24 (1:1); «Toolkit» 9:51 («безрисковый уровень»); «5 Simple Steps» [SRC-15, SRC-08] |
| R21 | Add size: Shares_add = Equity × 1% / (Price_add − Stop_current); its risk counts in R16 | `add_size = full_1pct / half_pyramid / 0.5pct` | M-015; D-010 OPEN (risk per add-on leg) | `leg_risk=1.0`, `camp_risk=2.0` (campaign cap) | refines | — |
| R22 | No adds when position market value ≥ 25% of equity; no forced selling | `max_position_pct_for_adds = 25% / none / 15% / 35%` | D-011 OPEN (per-name caps) | none | refines | — |
| R5 | If days_until_next_earnings < 14 (calendar), entry and add are forbidden; at 14 allowed | — | no home → APEX-PROPOSAL M-017 | none | new | «Scan Weekly» 8:03, 9:53 [SRC-16] |
| R6 | Earnings reaction candle is not a signal. After earnings a new breakout closing above the earnings high and a continuation model are required | `post_earnings_min_wait = 0 / 5 / 10` trading days | no home → APEX-PROPOSAL M-018 | none | new | Рассылки Sublime |
| R29 | Open positions are held through earnings, normal stops apply; gap losses on earnings days are counted separately in the backtest | `earnings_open_positions = hold / exit_if_unprotected / exit_all` | no home → APEX-PROPOSAL M-019 | none | new | Интервью 5:11; «videoplayback» 9:12 [SRC-14] |
| R31 | Live/screener: acquisition targets excluded after a deal is announced; buyer: no new entries during the deal, adds only to profitable positions. Backtest: not modelled until deal data exists | `mna_filter = full / targets_only / none`; `history_source = ticker / predecessor` | no home → APEX-PROPOSAL M-022 | none | new | «Scan Weekly» 8:18–9:27 [SRC-16] |
| R34 | No sector concentration limit; concentration limited by R14–R16 and R22 | `sector_cap = none / 40pct_value / 3_positions` | D-011 OPEN (lists "sector" among caps) | none | refines | «Guide 2025» 8:05 [SRC-15] |
| R35 | Weekend: scan, filters (R23–R25), ranking (R26), watchlist of 5–10. Weekdays: retest and signals on the watchlist (R27, R28), buy-stop, daily stop update for all positions | `routine = weekly_watchlist / daily_full / weekly_all` | no home → APEX-PROPOSAL M-023 | none | new | «Routine» 1:09–2:26; «videoplayback» 3:19 (алерты); Blueprint PDF [SRC-22, SRC-04] |

### 1.1 D-013 and D-014

- **D-013 (Short profile, OPEN):** spec v2 R1 excludes Short entirely ("Short исключён"; spec status "Автор + наш выбор
  (автор шортит в Bear)"). It does not cover mirrored rules, borrow or locate. D-013 stays OPEN; A0.9 records the PO
  comment.
- **D-014 (Fundamental filters, OPEN):** spec v2 has **no fundamental screen**. No rule R0–R35 states a fundamental
  criterion (R31 is a corporate-event filter, R5/R6/R29 are earnings-date filters, none is a fundamental criterion).
  D-014 stays uncovered.

## 2. Conflicts

Every item below is **PO priority: spec v2 baseline** (G1 answer 4). R0 is cited, not applied; the engineer chooses
no baseline. REFERENCE is the research reference configuration; changing it is A0.11 work after A0.9/A0.10.

### C1 — M-008 vs R24 (CONFLICT)
**PO priority: spec v2 baseline.**

- Registry (`01` §2, M-008, SOURCE-CONFIRMED): "Daily close is above SMA20, SMA50 and SMA200 (bull profile)".
- Spec v2 R24: "Дневной: Close > SMA50 и SMA200" (SMA20 not in the baseline; `mtf_filter = guide2025 / routine_sma20 /
  sma200_only`; refs «Guide 2025» 5:58; «Routine» 12:03).
- Verdict: CONFLICT on SMA20. `routine_sma20` presumably keeps the registry form; the spec does not say so in text,
  so this is unverified. Weekly (M-007) matches R24 weekly. R24 monthly condition ("Close > max(High) прошлого
  календарного года") has no M home.

### C2 — M-012 vs R13 (CONFLICT)
**PO priority: spec v2 baseline.**

- Registry (`01` §2, M-012, SOURCE-PARTIAL): "ATR(5) × 2–4 examples".
- Spec v2 R13: baseline ATR(15) × 4; variants `atr_mult = 4 / 5 / 6`, `atr_period = 15 / 14 / 20`. The spec grid
  contains neither ATR(5) nor multipliers 2 or 3.
- Verdict: CONFLICT (period and multiplier range). M-011 (ATR used for stops) is the same.

### C3 — M-010 vs R28 (CONFLICT)
**PO priority: spec v2 baseline.**

- Registry (`01` §2, M-010, SOURCE-CONFIRMED / PARTIAL): "Bull Flag provides tactical entry pattern" (assisted review
  pending exact geometry; D-005 OPEN lists pole, retracement, flag duration, volume contraction, pivot).
- Spec v2 R28: Type 2 = price above ATH, a day with Low ≤ SMA20 after the last high, closes above SMA50, then a
  Donchian-20 breakout signal. R7 cites "рассылки (continuation pattern)" as source; spec v2 contains no pole or
  retracement geometry.
- Verdict: CONFLICT (pattern definition differs: pole/flag geometry vs SMA20 pullback). Whether the author's
  "continuation pattern" equals the registry's Bull Flag is unverified.

### C4 — M-001…M-005 vs R4 / R8 / R27 (CONFLICT at method level)
**PO priority: spec v2 baseline.**

- Registry (`01` §1, §2): "4PS is a monthly cycle: Phase 1 Proven Performance → Phase 2 Consolidation Base → Phase 3
  Breakout → Phase 4 Confirmed Trend"; M-001 "Classify 4 phases on Monthly"; M-003 "Phase 2 is sideways
  consolidation/base"; M-004 "Phase 3 is breakout from Phase 2 base"; M-005 "Phase 4 is confirmed new trend"
  (all SOURCE-CONFIRMED).
- Spec v2: R4 "Close > max(High) за всю историю" (absolute ATH, daily); R8 "число торговых дней от предыдущего ATH до
  пробоя ≥ 126"; R27 Type 1 = ATH break + retest + signal. Spec v2 has no monthly phase classifier; R24 monthly
  condition and R25 stand in for Phase 1.
- Verdict: CONFLICT on method (daily ATH/consolidation screening instead of a monthly four-phase state machine;
  R8 measures from the previous ATH, not a base range/width as in D-002). R27 does not contradict M-006 ("do not enter
  on an unconfirmed Phase 3 breakout"): the retest plus breakout signal plays the confirmation role; the mapping to
  D-004 (what confirms Phase 4) is for the PO.

### C5 — REFERENCE `atr_period` vs R13 (CONFLICT)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:22`): `atr_period=7`. Spec v2 R13: baseline `atr_period = 15`.
- Verdict: CONFLICT. (`atr_mult=4` equals R13.)

### C6 — REFERENCE `ath` vs R4 (CONFLICT)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:16`): `ath=False` (ATH requirement off). Spec v2 R4: ATH break is mandatory, no variants.
- Verdict: CONFLICT.

### C7 — REFERENCE `regime` vs R2 (CONFLICT)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:28`): `regime="none"` (no market regime gate), `breadth_x=50`, `pyhl=False`. Spec v2 R2:
  new entries only in Bull (SPX above daily and weekly SMA200).
- Verdict: CONFLICT. D-012 stays OPEN.

### C8 — REFERENCE `addon` vs R20 (CONFLICT)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:26`): `addon="none"` (no add-ons; alternatives in code: `target`, `flag`). Spec v2 R20: add at
  profit ≥ 1R on a Type 2 signal; baseline confirmed by spec §0 "Подтверждено: R11 … и R20".
- Verdict: CONFLICT.

### C9 — REFERENCE `mode` vs R32 (CONFLICT)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:30`): `mode="split+dividend"`. Spec v2 R32: baseline `price_adjustment = split_only`
  (variant `split_div`).
- Verdict: CONFLICT (baseline differs; both are in the spec grid). D-006 OPEN.

### C10 — REFERENCE `expiry` vs R11 (CONFLICT, REFERENCE only)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:18`): `fill="stop"`, `expiry=10`. Spec v2 R11: `buy_stop_valid_days = 1 / 3 / 5`, baseline 1 (spec
  marks the validity period as a hypothesis). M-009 and the buy-stop mechanism itself match.
- Verdict: CONFLICT on expiry (10 vs 1). Found while verifying; not in the original five candidates.

### C11 — REFERENCE `trigger` vs R18 (CONFLICT, REFERENCE only)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:22`): `trigger="close"` (stop evaluated on the close; alternative `intraday`). Spec v2 R18:
  hybrid exit; first touch uses Low ≤ Stop with fill at min(Open, Stop), then close-based second break.
- Verdict: CONFLICT. Hybrid and second-break modes have no REFERENCE counterpart. Found while verifying.

### C12 — REFERENCE `exit_model` vs R19 (CONFLICT, REFERENCE only)
**PO priority: spec v2 baseline.**

- REFERENCE (`config.py:24`): `exit_model=1`, `sma_closes=1`. Per `runner.py:371-374`, model 1 is ATR only, model 2 is SMA
  only, model 4 is ATR + SMA (`sma_k` is set for models 2 and 4); the spec baseline corresponds to model 4. Spec v2 R19: SMA50 exit in parallel with R13 and R18 (baseline `SMA50`). M-013 matches R19.
- Verdict: CONFLICT (REFERENCE lacks the parallel SMA50 exit). Found while verifying.

## 3. Rules without an M/D home (APEX-PROPOSAL)

Highest registry ID used today: **M-016** (verified with grep over `docs/`; no M-017 or higher exists). Proposed IDs
continue after M-016. Status for all rows: **PROPOSED, PO to decide**. These are proposals of the PO's spec v2, not
registry entries; no row is added to `01`.

| Proposed ID | From | Proposal (spec v2 text, paraphrased) | Status |
|---|---|---|---|
| M-017 | R5 | Earnings blackout: no entry or add when days_until_next_earnings < 14 (calendar) | PROPOSED, PO to decide |
| M-018 | R6 | Earnings reaction candle is not a signal; new breakout above the earnings high required | PROPOSED, PO to decide |
| M-019 | R29 | Open positions held through earnings; earnings-day gap losses counted separately | PROPOSED, PO to decide |
| M-020 | R12 | Skip entry if Open_next > Close_signal + 1 × ATR(15) | PROPOSED, PO to decide |
| M-021 | R23 | Liquidity SMA50(Volume) > 1M and ≥ 2520 trading days of history | PROPOSED, PO to decide |
| M-022 | R31 | M&A filter (live/screener only; not modelled in backtest) | PROPOSED, PO to decide |
| M-023 | R35 | Weekly watchlist routine (weekend scan, weekday signals) | PROPOSED, PO to decide |
| M-024 | R3 | US-only universe (NYSE, NASDAQ, no ETFs) | PROPOSED, PO to decide |
| M-025 | R26 | Candidate ranking: mean of R² rank and consolidation-duration rank | PROPOSED, PO to decide |
| M-026 | R33 | No sector filter (sector strength via R24) | PROPOSED, PO to decide |
| M-027 | R30 | Trail tightens 4 → 2 × ATR(15) on SPX regime loss | PROPOSED, PO to decide |

## 4. Data gaps

No synthetic data is proposed anywhere. Access date for every URL: **2026-12-09** (HTTP status = reachability only;
page content was not analysed beyond what is stated). "Coverage" is `not stated publicly` unless a public page
states it; claims not verified are marked `unverified`.

| Gap | Needed by | Free source candidate (URL) | Coverage | Status |
|---|---|---|---|---|
| Historical earnings dates | R5, R6, R29 | yfinance `Ticker.get_earnings_dates`: https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_earnings_dates.html (reached, HTTP 200). SEC EDGAR 8-K filings (Item 2.02 results of operations) as a filing-date proxy: https://www.sec.gov/edgar/sec-api-documentation (HTTP 200), https://www.sec.gov/files/form8-k.pdf (HTTP 200) | yfinance: history depth and delisted tickers `not stated publicly`. EDGAR: depth, whether Item 2.02 date equals the report date and pre/post-market timing `unverified` | candidate, unverified; otherwise `not modelled` (spec §10 asks for "исторические даты отчётов") |
| M&A events | R31 | none identified. EDGAR 8-K item list (https://www.sec.gov/files/form8-k.pdf) names deal-related items but no structured deal database is stated | `not stated publicly` | `not modelled` (spec R31 itself: not modelled in backtest) |
| 10-year pre-history | R23, R25 | Same free sources as D-017 (yfinance) and the D-018 survivorship study: `docs/parameter-research/option-b/README.md` | Delisted price history: `not stated publicly` per that README; A0.6l probe measures it | dependent on A0.6l / D-018 coverage report; otherwise `not modelled` for names without 10 years |
| Sector data | R33 (and R34 variants) | EDGAR company records carry SIC codes (https://www.sec.gov/edgar/sec-api-documentation, HTTP 200; SIC content on that page `unverified`). Point-in-time GICS: no free source identified | `not stated publicly` | baseline `sector_filter = none` needs no data; variants `not modelled` |

## 5. Spec observations (not edits)

- R5 text allows entry at exactly 14 calendar days and forbids below 14; spec §8 summary says "за 14 календарных дней
  до отчёта" which could read as including 14. A0.11 must test 13 vs 14 (PO brief).
- R20 states that profit ≥ 1R "при стопе R13 … означает, что стоп уже не ниже цены входа". This holds only when ATR
  does not grow after entry (stop = HighestClose − 4 × ATR(15) and R = 4 × ATR at entry); the variant `protected`
  exists for this reason. Observation only.
- R11 spec status is "Автор" while its 1-day validity is called a hypothesis in the same row.
- R2 / R10 / R24 and `weekly` bar handling must use closed bars only (`tasks.md`); spec R2 says "по закрытым свечам".
