# Parameter research protocol — A0.6 (backtest design)

| | |
|---|---|
| **Task** | A0.6 — Parameter research protocol (issue #5). Experiments: A0.6b (issue #9), out of scope here. |
| **Status** | `APEX-PROPOSAL / draft for PO`. Protocol version `pr-0.1` (draft). |
| **Prepared** | 2026-11-30 |
| **Binding input** | PO answers Q1–Q4 at G1 (issue #5 comment "PO answers to grooming questions (G1)"). |

> **This protocol accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision**
> (`00-MASTER-SPEC.md` §0.1). Every number below is either a cited source candidate (`SC-xxx` / `DX-xx`
> from `docs/source-research/`) or an `APEX-PROPOSAL`. No value is a default. Nothing here may be copied
> into a Strategy Profile, a rule engine or a fixture as an accepted value. Windows, grids, cost
> assumptions and robustness cut-offs are proposals: **PO approval is required before any run in #9.**

## 0. Purpose and how the results are used

This protocol fixes, **before any backtest is run**, what #9 (A0.6b) will search, on which windows, with
which metrics, and under which anti-overfit and integrity rules (`04` §4, `00` §12.2). It turns the source
findings of A0.1 / A0.1b / A0.1c (`docs/source-research/`) into a bounded search space.

Use of results, per PO answer Q2 (two-step closure of A0.2–A0.5):

1. **Now (A0.2–A0.5):** the *structure* of the rules (which indicators, phases, conditions) can be closed on
   source evidence alone. Numeric values stay configurable / manual-review, labelled `APEX-PROPOSAL`;
   no invented thresholds (`00` §0.1). This protocol is not a precondition for step 1.
2. **After #9:** separate PO decision(s) may set default values using the #9 evidence. #9 reports evidence
   only; it never sets a value.

Out of scope (issue #5): running backtests, downloading data, writing code or the `research/` sandbox (→ #9);
choosing the data source (PO, see §7 and D-017); editing `01` / `06`; short-side research beyond marking
D-013 `no`; chart-image analysis (source-research Q11).

## 1. Conventions

| Label / format | Meaning |
|---|---|
| `[SC-xxx]`, `[DX-xx]` | Value taken from `docs/source-research/claims.md` / `discrepancies.md`. The claim's flag (`rule` / `example`) and caveats carry over. |
| `caption-unverified` | Number from YouTube auto-captions; stays SOURCE-PARTIAL until the PO spot-checks it (source-research README §2.1). |
| `attribution unconfirmed` | From TradingView pages SRC-26…SRC-28 (source-research README §3 Q17). |
| `APEX-PROPOSAL (no source value)` | Exploratory value proposed by this protocol. No source gives a number for this parameter. Allowed by PO answer Q4 with the constraints in §1.1. |
| `APEX-PROPOSAL (research proxy)` | An algorithmic stand-in for an assisted/manual MVP rule (Phase 1, Phase 2, Bull Flag). Research-only; **not a rule definition** and never a candidate rule engine (`00` §3.5, §3.9). |
| `[spec, not a source]` | Value that appears in `00`/`01` but has no reached source (as in the source-research pack). |
| `not researchable until PO supplies a range` | No source value, and this protocol proposes no range. |

### 1.1 Constraints on exploratory ranges (PO answer Q4)

- Coarse grid, **3–5 points per numeric parameter**, each range with a written rationale.
- Goal: find **plateaus**, not a single best point (§5.3).
- Every such range carries `APEX-PROPOSAL (no source value)`.
- Grids are proposals: the PO approves the final search space before any run in #9.
- Categorical switches (e.g. `close` vs `high`) are option sets, not ranges; each option is still cited or labelled.

### 1.2 Caption figures (PO answer Q3)

Caption values SC-068, SC-078, SC-079 (Phase 1 history 5–10 years / ≥10 years; Phase 2 "≥3" / "3–6 months as a
minimum") enter **only as cited search-space candidates, never as defaults**. They are a weak source
(auto-captions, `caption-unverified`) and internally inconsistent (DX-25: "at least 3 months" vs "typically 3 to
6 months as a minimum"). If the PO spot-check (source-research README §2.1) changes a caption number, the grid
is updated by a protocol version bump before #9 runs.

### 1.3 Source-confirmed values are not searched

Values that are already `SOURCE-CONFIRMED` in `01` §2 are held fixed and not tuned:
Monthly as the 4PS timeframe (M-001; SC-012); Weekly SMA50 / SMA200 (M-007; SC-014); Daily SMA20 / SMA50 / SMA200
(M-008; SC-015); entry above the high of the confirming breakout bar (M-009; SC-021); no entry on an unconfirmed
Phase 3 (M-006; SC-007); add-ons to winners only (M-015; SC-032). Varying them would be research on the
methodology itself, which is not requested.

## 2. Decision coverage (D-001…D-016)

"Researchable by backtest" means a historical simulation can produce evidence that helps the PO choose a value.
`partial` = only part of the decision is numeric/testable, or the rule is assisted/manual in MVP so only a
research proxy can be tested.

| Decision | Researchable | Reason | Linked M-xxx | Protocol section |
|---|---|---|---|---|
| D-001 Phase 1 measurable definition | partial | Phase 1 is assisted/manual in MVP (`00` §3.5). Only a research proxy (`APEX-PROPOSAL (research proxy)`) can be tested; it is not a rule definition. Smoothness has no source measure (SC-077). | M-001, M-002 | §3.1 |
| D-002 Phase 2 base requirements | partial | Duration and width testable via proxy; number of boundary tests / shape has no approved algorithm (`00` §3.6) → not researchable until PO supplies a range. Base detection in MVP is assisted (E4.4); any detector here is a research proxy. | M-003 | §3.2 |
| D-003 Phase 3 breakout confirmation | yes | Close basis, buffer, number of closes, volume, ATH and invalidation can be tested as Monthly event rules. Monthly sample size is small (§4.4). | M-004, M-006 | §3.3 |
| D-004 Phase 4 confirmation | partial | Which event *defines* Phase 4 is a methodology definition (SC-010 AMBIGUOUS, DX-03); a backtest can only compare the outcomes of the candidate definitions. | M-005, M-010 | §3.4 |
| D-005 Bull Flag criteria | partial | Assisted review in MVP (`00` §3.9). Geometry can be studied only through a research proxy; only the three-point structure has a source (SC-018). | M-010 | §3.5 |
| D-006 Moving average data basis | partial | Sensitivity of results to adjustment mode is testable; the policy choice (adjusted vs unadjusted, corporate-action handling) is a data-policy decision. Never mix modes inside a run (§6). | M-007, M-008 | §3.10 |
| D-007 Entry trigger and order semantics | yes | Offset, signal count, fill model and expiry are testable. Pullback entries (SC-093, SC-095) are a scope question (DX-22 b) and are not searched. | M-009 | §3.4 |
| D-008 Initial stop model | yes | ATR period, multiplier, method, trailing cadence and trigger basis are testable. Timeframe: daily per source (SC-087, SC-102). | M-011, M-012 | §3.6 |
| D-009 Trend exit hierarchy | partial | ATR / SMA50 / Donchian combinations are testable; `STRUCTURE_SUPPORT` is manual/assisted with no source (SC-029) → not researchable until PO supplies a definition. M-013's source is questioned (DX-02). | M-011, M-013 | §3.7 |
| D-010 Add-on sizing | partial | Add-on trigger and leg risk testable on a portfolio simulation; the per-campaign mapping is AMBIGUOUS (DX-04, DX-10). | M-014, M-015 | §3.8 |
| D-011 Portfolio / day risk caps | partial | A backtest shows drawdown / heat trade-offs of the cited caps, but the choice reflects the PO's risk tolerance, not an optimum. Mapping of published caps to fields is AMBIGUOUS (DX-04). | M-014 | §3.8 |
| D-012 Market regime restriction | partial | Candidate classification methods (SC-063, SC-064, SC-065) can be compared; the policy (hard no-entry vs warning) is a PO choice. Only "block new entries" vs "no filter" can be simulated; a warning has no backtest effect. | M-016 (bear side, context only) | §3.9 |
| D-013 Short profile | **no** | Out of MVP; short is disabled by default (`00` §3.10, `07` §8). Mirrored rules are not published (DX-05, DX-30). Issue #5 forbids proposing short-side research. | M-016 | — |
| D-014 Fundamental filters | **no** | Needs point-in-time fundamentals (publication timestamps, `00` §7.3, `04` §2 Backtest). Free research data (§7) has none; using current fundamentals would be look-ahead. Also not part of the 4PS definition (`00` §17). | — | — |
| D-015 Market data vendor | **no** | Not a strategy parameter: production vendor choice (licensing, real-time, budget). PO answer Q1 keeps it separate from the research data source (D-017, §7). | — | §7 (impact only) |
| D-016 Deployment and user model | **no** | Not a strategy parameter (product / infrastructure). | — | — |

Not a D-001…D-016 item but needed by the search: universe / scanner filters (no canonical D-xxx covers this;
source-research README §3 Q8). They are used here only to build the research universe (§4.1), labelled
per value.

## 3. Search space

### 3.0 Reading the tables

- **Values**: each candidate with its citation or label. Cited values keep the source's flag and caveats.
- **Points**: number of values searched.
- Grid sizes and the evaluation budget are in §3.11.
- Every block is evaluated against a fixed **reference configuration** (§3.12). It is a research anchor
  chosen before any run, **not a default and not a recommendation**.

### 3.1 Phase 1 — Proven Performance (D-001) — research proxy

All Phase 1 detection is `APEX-PROPOSAL (research proxy)`. Proxy: on completed Monthly bars, a prior up-move
segment ending where the Phase 2 base (§3.2) starts; measured from the segment's lowest close to its highest
close before the base. The proxy defines nothing in the product; Phase 1 stays assisted/manual (`00` §3.5).

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Minimum price history before decision date (years) | 5 `[SC-078, rule, caption-unverified]`; 10 `[SC-068 (scan filter), SC-078, rule, caption-unverified]` | 2 | Cited candidates only (Q3). Note (claims.md §4): these are *history length*, not necessarily prior-trend duration. DX-25. |
| Phase 1 minimum move (% from segment low close to high close) | 25, 50, 100 — `APEX-PROPOSAL (no source value)` | 3 | Roughly doubling steps from moderate to strong. The author's examples (85%, ~80%, 362% — SC-002, `example`) are **not** used to set values (SC-002: "Do not derive a threshold from them"). |
| Phase 1 minimum duration (completed Monthly bars) | 6, 12, 24 — `APEX-PROPOSAL (no source value)` | 3 | Half-year / year / two years; log-spaced so the plateau check (§5.3) has comparable steps. No source gives a trend-duration minimum (claims.md §4). |
| Phase 1 maximum drawdown inside segment (% from running peak close) | 20, 35, 50 — `APEX-PROPOSAL (no source value)` | 3 | Even steps from a tight to a loose trend; "tolerated drawdown" is unresolved in `01` §6 with no source value. |
| Smoothness: R² of a linear fit to log monthly close over the segment | off, 0.6, 0.8 — `APEX-PROPOSAL (no source value)` | 3 | SC-077 ("clean linear trends", `rule`) gives the idea but no measure. R² of log-price is one possible proxy; `off` tests whether the filter matters at all. |

### 3.2 Phase 2 — Consolidation Base (D-002) — research proxy

Proxy (`APEX-PROPOSAL (research proxy)`): a base is a window of N completed Monthly bars whose
high-to-low range (`max(high) / min(low) − 1`) stays at or below the width limit; `base_high` = window max high,
`base_low` = window min low. MVP base marking stays assisted (`00` §3.6, E4.4).

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Minimum base duration (completed Monthly bars) | 3 `[SC-079 "at least 3 months", rule, caption-unverified; SC-078 lower bound]`; 6 `[SC-078 "3 to 6 months as a minimum", upper bound, rule, caption-unverified]`; 12 — `APEX-PROPOSAL (no source value)` | 3 | 3 and 6 are the two inconsistent caption figures (DX-25), kept separate (Q3). 12 tests the qualitative claim "the longer the consolidation the bigger the breakout" (SC-005, SC-080, `example`; no value). Base examples 8 / 10 months / 13 years (SC-004, `example`) are not used as values. `00` §3.3 / §3.6 "3–6 months" is `[spec, not a source]` (DX-16). |
| Maximum base width (%) | 20, 35, 50 — `APEX-PROPOSAL (no source value)` | 3 | Even steps from tight to wide. No source gives a width (claims.md §4). |
| Number of boundary tests / shape | — | 0 | **Not researchable until PO supplies a range.** No source value, and `00` §3.6 keeps it "if the algorithm is approved". |

### 3.3 Phase 3 — Breakout (D-003)

Monthly breakout above `base_high` of a qualifying base (§3.2), evaluated on completed Monthly bars only.

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Breakout price basis | `close` above `base_high`; `high` above `base_high` | 2 (categorical) | `close`: daily breakouts are close-based in the source `[SC-022, rule]`, but SC-022 is about daily entries; on Monthly it is `APEX-PROPOSAL`. `high`: `APEX-PROPOSAL (no source value)`, included as the contrast case. |
| Breakout buffer above `base_high` (%) | 0, 1, 3 — `APEX-PROPOSAL (no source value)` | 3 | 0 = no buffer; 1 and 3 test whether small and moderate buffers filter fake breakouts. `00` §3.7: buffer not published. |
| Number of consecutive Monthly closes above level | 1, 2, 3 — `APEX-PROPOSAL (no source value)` | 3 | Not published for Monthly (claims.md §4). SC-081 "second or third breakout signal" (`caption-unverified`) is about daily signals and is used in §3.4, not here. |
| Volume confirmation: breakout-month volume / mean of prior 6 Monthly volumes | off, 1.0, 1.5 — `APEX-PROPOSAL (no source value)` | 3 | No source gives a breakout-volume rule; the "volume increasing" items (SC-044, SC-051, SC-053) are scanner filters. `off` included. Volume only where valid for the instrument (`00` §3.7). |
| New all-time high required at breakout | off; on `[SC-067, rule]` | 2 (categorical) | SC-067: Phase 3 → 4 "needs to be hitting new record highs" (SOURCE-CONFIRMED qualitative). Whether it is part of the Phase 3/4 definition is open (D-003, D-004). |
| Breakout bar strength: close location `(close − low) / (high − low)` minimum | off, 0.5, 0.75 — `APEX-PROPOSAL (no source value)` | 3 | SC-020 / SC-076 (`rule`): a strong breakout closes "near the high"; no threshold. 0.5 = upper half, 0.75 = upper quarter. |
| Invalidation (Phase 3 → Phase 2) | Monthly close back below `base_high` `[SC-007 "drops back into Phase 2", rule — concept]`; Monthly close below base midpoint — `APEX-PROPOSAL (no source value)` | 2 (categorical) | SC-007 confirms the fake-breakout concept, not the exact level. |

### 3.4 Phase 4 confirmation vs entry trigger (D-004, D-007)

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Phase 4 confirmation event (candidate definitions, compared by outcome only) | **A**: Monthly breakout (§3.3) + completed Weekly/Daily SMA checklist (M-007, M-008; SC-013…SC-015) + a Daily bull flag that confirms the breakout `[SC-010, AMBIGUOUS; SC-021]`; **B**: Monthly breakout + completed Weekly/Daily SMA checklist; bull flag treated only as a separate `EntrySetup` (`00` §3.9) | 2 (categorical) | The two readings of SC-010 / DX-03 (source-research README §3 Q6). The backtest compares outcomes; it does not decide which is the 4PS definition (D-004 is a PO definition). |
| Daily breakout signal count before entry | 1 — `APEX-PROPOSAL` (first signal; M-009 does not specify a count); 2, 3 `[SC-081, rule, caption-unverified]` | 3 | SC-081: "wait for the second or the third breakout signal". What a "signal" is: DX-22 (a); research uses a Daily close above the prior 20-day high as the signal, `APEX-PROPOSAL (research proxy)`, form per SC-101 `[attribution unconfirmed]`. |
| Entry offset above breakout-bar high (fraction of the breakout bar's high − low range) | 0 `[SC-021, rule]`; 0.1, 0.25 — `APEX-PROPOSAL (no source value)` | 3 | Offset form "% of the range of the breakout bar" `[SC-101, rule, attribution unconfirmed]`, value not stated; "a few points" `[SC-082, rule]` has no unit. |
| Fill model | stop order at trigger, filled at `max(trigger, open)` on the next bar(s) (gap-aware); next-bar open after a Daily close above trigger — both `APEX-PROPOSAL` | 2 (categorical) | `00` §12.1 requires a configurable entry fill; both avoid same-close fills (§6). |
| Trigger expiry (Daily bars after setup confirmation) | 5, 10, 20 — `APEX-PROPOSAL (no source value)` | 3 | One week / two weeks / one month of sessions. No source gives an expiry (D-007). |
| Pullback entries (retest SC-070, 200-day reset SC-093, pullback scan SC-095) | — | 0 | **Not searched.** MVP scope question (DX-22 b). Retest *as part of the bull-flag sequence* (SC-070) is covered by §3.5. |

### 3.5 Bull Flag (D-005) — research proxy

Structure from source `[SC-018, rule]`: an initial move up out of consolidation (pole), a pullback (flag), then a
move above the high of point 1 (pivot). Daily timeframe `[SC-019, rule]`. All geometry below is
`APEX-PROPOSAL (research proxy)`. MVP stays assisted review; full automatic detection needs formal criteria
and precision/recall checks (`00` §3.9). V1 Lovable thresholds are not used.

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Pivot / trigger level | high of point 1 `[SC-018, rule]` | 1 (fixed) | Source structure. |
| Pole length (Daily bars) | 5, 10, 20 — `APEX-PROPOSAL (no source value)` | 3 | One / two / four weeks. |
| Pole minimum gain (%) | 5, 10, 20 — `APEX-PROPOSAL (no source value)` | 3 | Doubling steps. |
| Maximum retracement of the pole (%) | 25, 50, 75 — `APEX-PROPOSAL (no source value)` | 3 | Even steps; SC-018 says only "a slight decline". |
| Maximum flag duration (Daily bars) | 5, 10, 20 — `APEX-PROPOSAL (no source value)` | 3 | One / two / four weeks. |
| Volume contraction: mean flag volume / mean pole volume, maximum | off, 1.0, 0.8 — `APEX-PROPOSAL (no source value)` | 3 | `off` tests whether volume matters; 1.0 = no expansion; 0.8 = clear contraction. No source value (claims.md §4). |
| Expiry / invalidation | uses §3.4 trigger expiry; flag invalid on a Daily close below the flag low — `APEX-PROPOSAL` | — | Shared with §3.4 to avoid a second expiry grid. |

### 3.6 ATR stop: period, timeframe, multiplier, cadence (D-008)

Distinct source values are **not merged** (DX-01, DX-19). They are kept as separate named presets; the cross
grid around them is exploratory.

| Preset | Period × multiplier | Citation |
|---|---|---|
| S-1a / S-1b / S-1c | ATR(5) × 2 / × 3 / × 4 | `[SC-024, example]` — 5 days "just as an example", multipliers "between 2 to 4" (× 3 = interior of the cited range). `00` §9.4 ATR(5) × 4 review preset is `[spec, not a source]`. |
| S-2 | ATR(7) × 4 | `[SC-025, example]` |
| S-3 | ATR(15) × 4 | `[SC-102, rule, attribution unconfirmed]` |

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| ATR period (Daily bars) | 5 `[SC-024]`, 7 `[SC-025]`, 15 `[SC-102, attribution unconfirmed]` | 3 | Cited values only; no other period is added. |
| ATR multiplier | 2, 3, 4 `[SC-024 range]`; 4 also `[SC-025, SC-102, SC-071 "at least a 4X", caption-unverified]`; 5, 6 — `APEX-PROPOSAL (no source value)` | 5 | 5 and 6 explore SC-071 "regularly … greater than four" (`caption-unverified`), which gives no value. Period × multiplier combinations that are not one of S-1…S-3 are `APEX-PROPOSAL (no source value)` as combinations. |
| ATR timeframe | Daily `[SC-087, rule; SC-102]` | 1 (fixed) | Weekly ATR: not researchable until PO supplies a range (no source). |
| ATR smoothing method | Wilder; simple mean of true range — `APEX-PROPOSAL (no source value)` | 2 (categorical) | `02` §5 requires the method be stated; sources do not state it. |
| Initial stop reference | entry fill price `[SC-024 "distance from entry point", example]` | 1 (fixed) | |
| Trailing: same formula, same width as initial | `[SC-026, rule; SC-074]` | 1 (fixed) | Trail is as wide as the original stop. |
| Trailing update cadence | daily, weekly — `APEX-PROPOSAL (no source value)` | 2 (categorical) | Cadence not found in sources (claims.md §4). |
| Trailing reference price | highest close since entry; highest high since entry — `APEX-PROPOSAL (no source value)` | 2 (categorical) | |
| Stop trigger basis | intraday low touches stop (fill at `min(stop, open)`); Daily close below stop (fill next open) — `APEX-PROPOSAL (no source value)` | 2 (categorical) | Price basis not in sources (SC-024, SC-026). Stop ratchets up only (`04` §2 Risk monotonicity). |

### 3.7 Exit hierarchy (D-009)

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Exit model | (1) ATR trail only `[SC-026]`; (2) Daily SMA50 breach only `[M-013 as written; source questioned, DX-02 — no reached source]`; (3) Donchian 20-day low trail `[SC-083, SC-084, rule, caption-unverified; DX-20]`; (4) first of ATR trail or SMA50 breach; (5) first of ATR trail or Donchian 20 low | 5 (categorical) | (4) and (5) are combinations: `APEX-PROPOSAL`. The 100 SMA and Donchian 55 (SC-088) are named in the source only as other people's methods (`example`, "not a rule") and are not searched. |
| SMA50 breach: consecutive Daily closes below SMA50 | 1, 2, 3 — `APEX-PROPOSAL (no source value)` | 3 | Applies to models (2), (4). |
| Donchian period (Daily bars) | 20 `[SC-083, caption-unverified]` | 1 (fixed) | |
| Donchian breaks before exit | 1 — `APEX-PROPOSAL`; 2 `[SC-084, rule]` | 2 | Applies to models (3), (5). What counts as a break: Daily close below the channel low, `APEX-PROPOSAL` (SC-084 leaves it open). |
| ATR component in (1), (4), (5) | the five source presets S-1a…S-3 (§3.6) | 5 | Exit block reuses source presets only, not the exploratory cross grid. |
| `STRUCTURE_SUPPORT` / key-level tightening | — | 0 | **Not researchable until PO supplies a definition** (SC-029 no source; SC-074, SC-090 "key levels" undefined). |

### 3.8 Risk caps and add-ons (D-010, D-011)

Portfolio-level simulation. Field mapping follows `00` §9.3; which published cap maps to which field is
AMBIGUOUS (DX-04) — the grid tests the cited values in each field without deciding the mapping.

| Parameter (field) | Values | Points | Rationale |
|---|---|---|---|
| `risk_per_leg_pct` | 0.5 `[SC-033, rule]`; 1 `[SC-035, rule; SC-036, example]`; 2 `[SC-033, SC-037, SC-038, SC-039, rule]` | 3 | Endpoints and the 1% leg figure, kept separate. |
| `max_campaign_risk_pct` (per stock, all legs) | 1 `[SC-035 "never … more than 1% per stock", rule]`; 2 `[SC-038 "2% per investment", rule — mapping AMBIGUOUS, DX-04]` | 2 | Combinations with `risk_per_leg_pct` > `max_campaign_risk_pct` are invalid and skipped. |
| `max_portfolio_open_risk_pct` | 10 `[SC-033 "max risk allocation 10%–20%", rule]`; 20 `[SC-033; SC-038 "20% across all investments", rule; SC-072, caption-unverified]` | 2 | Whether "max risk allocation" equals "20% across all investments" is open (DX-04). |
| New risk opened per day, max (`daily_loss_limit_pct` reading) | 2, 6 `[SC-033 "Risk per day: 2% to 6%", rule]`; 4 (interior of the cited range) | 3 | The meaning of "risk per day" (new risk vs loss limit) is AMBIGUOUS; research reads it as a cap on new risk opened per day, `APEX-PROPOSAL`. |
| Add-on trigger | none (control, `APEX-PROPOSAL`); breakout above the previous leg's 1:1 R target level `[SC-030, rule; SC-073, caption-unverified]`; subsequent bull flag in Phase 4 `[SC-031, rule]` | 3 (categorical) | DX-10: two triggers, possibly compatible; tested separately. |
| Add-on leg risk | 1% `[SC-030, SC-035, rule]` | 1 (fixed) | |
| Previous leg's stop → its entry when the add-on triggers | on `[SC-030, rule]` | 1 (fixed) | Gap/slippage still applies (`00` §9.2). |
| Risk tier by trend stage (lower risk early in Phase 4) | — | 0 | Not researchable until PO supplies a mapping (SC-034, no measure). |

### 3.9 Market regime (D-012)

Benchmark: S&P 500 (SC-042). Policy simulated: block new long entries when the regime is not bull. A warning-only
policy has no effect in a backtest and equals the `none` row.

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Regime method | none (control); S&P 500 close vs **weekly** SMA200 `[SC-063, SRC-20, rule, caption-unverified]`; S&P 500 close vs **daily** SMA200 — timeframe unspecified in `[SC-063, SRC-14 / SRC-21]`, daily reading `APEX-PROPOSAL`; breadth (share of universe above Daily SMA200) `[SC-064, rule — no cut-off]`; all three timeframes (M/W/D) bearish → stop `[SC-065, rule, caption-unverified]` | 5 (categorical) | DX-27. The proprietary trend filter (SC-098, SC-103; DX-28) is not implementable from sources and is not searched. |
| Breadth cut-off x: bull if share above ≥ x %, bear if ≤ (100 − x) %, else sideways | 50, 60, 70 — `APEX-PROPOSAL (no source value)` | 3 | SC-064 gives no percentage; lead L15's 42–56% was not found in sources. Applies to the breadth method only. |
| Monthly prior-year high/low bias (pyHL) as an extra filter | off; on `[SC-091, rule]` | 2 (categorical) | Calendar previous year, `APEX-PROPOSAL` reading (rolling vs calendar open, DX-26). Relates to M-001 / D-001; tested here because it is a stand-aside condition. |

### 3.10 Data basis (D-006)

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Price series for signals and indicators | split-adjusted OHLC; split- and dividend-adjusted OHLC — `APEX-PROPOSAL` | 2 (categorical) | Sensitivity only. One mode per run, for all OHLC and indicators; never mixed (`02` §4, §7.1). Close of the completed bar is the price basis for checks (`00` §3.2; DX-17). |

### 3.11 Search-space budget

Full grid = product of points in the block. **Evaluated** = configurations #9 actually runs. Blocks are
evaluated independently against the reference configuration (§3.12); upstream "winners" do not replace the
reference inside #9.

| Block | Decision | Full grid | Evaluated | Evaluation design |
|---|---|---|---|---|
| P1 × P2 Phase 1 / Phase 2 proxy | D-001, D-002 | P1 2·3·3·3·3 = 162; P2 3·3 = 9; joint 1,458 | 90 | P2 full (9) × P1 one-at-a-time around the reference (1 + 1 + 2·4 = 10) |
| B Phase 3 breakout | D-003 | 2·3·3·3·2·3·2 = 648 | 126 | Core full factorial basis × buffer × closes (18) × filters one-at-a-time (volume, ATH, strength, invalidation: 1 + 2 + 1 + 2 + 1 = 7) |
| C Phase 4 / entry | D-004, D-007 | 2·3·3·2·3 = 108 | 108 | Full factorial |
| F Bull Flag proxy | D-005 | 3⁵ = 243 | 243 | Full factorial (event study, §5.1) |
| S ATR stop | D-008 | 3·5·2·2·2·2 = 240 | 45 | Period × multiplier × method (30) + cadence / trail reference / trigger basis one-at-a-time on the 5 source presets (5 · 3 = 15) |
| X Exit hierarchy | D-009 | — (conditional) | 35 | (1) 5 presets; (2) 3; (3) 2; (4) 5 · 3 = 15; (5) 5 · 2 = 10 |
| R Risk / add-on | D-010, D-011 | 3·2·2·3·3 = 108; 90 valid | 90 | Full factorial of valid combinations (skip leg 2% with campaign cap 1%) |
| G Regime | D-012 | (4 + 3) · 2 = 14 | 14 | Full |
| D Data basis | D-006 | 2 | ≤ 10 | Both modes on the reference configuration and on the final shortlist (§4.3) only |
| **Total** | | | **≤ 761** | |

**Budget rule (`APEX-PROPOSAL`):** at most **800 evaluated configurations** in #9 across all blocks, all on the
development period only. The out-of-sample hold-out (§4.3) is touched **once**, by at most **10** shortlisted
configurations. Any extension of a grid or the budget needs PO approval and a protocol version bump *before*
the extra runs. #9 reports the number of configurations actually evaluated next to every result (multiple-testing
disclosure, §5.4).

### 3.12 Reference configuration (research anchor — not a default)

Fixed before any run so that blocks can be evaluated one at a time. Each value is the cited value where a single
one exists, otherwise the middle grid point. Choosing it says nothing about which value is right.

| Block | Reference values |
|---|---|
| P1 | history 10 y `[SC-068]`; move 50 %; duration 12; drawdown 35 %; smoothness off — `APEX-PROPOSAL` except history |
| P2 | duration 3 `[SC-079]`; width 35 % (`APEX-PROPOSAL`) |
| B | `close`; buffer 0; 1 close; volume off; ATH on `[SC-067]`; strength off; invalidation below `base_high` `[SC-007]` |
| C | definition B; signal count 1; offset 0 `[SC-021]`; stop-order gap-aware fill; expiry 10 |
| F | pole 10 bars, gain 10 %, retracement 50 %, flag 10 bars, volume off (used only where definition A needs a flag) |
| S | preset S-1c ATR(5) × 4 `[SC-024 range]`; Wilder; daily cadence; highest close; Daily close trigger |
| X | ATR trail only `[SC-026]` |
| R | leg 1 % `[SC-035]`; campaign 1 % `[SC-035]`; portfolio 20 % `[SC-038]`; daily new risk 6 % `[SC-033]`; add-on none |
| G | none |
| D | split- and dividend-adjusted |
