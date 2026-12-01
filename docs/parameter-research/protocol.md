# Parameter research protocol — A0.6 (backtest design)

| | |
|---|---|
| **Task** | A0.6 — Parameter research protocol (issue #5). Experiments: A0.6b (issue #9), out of scope here. |
| **Status** | `APEX-PROPOSAL / draft for PO`. Protocol version `pr-0.3` (draft; `pr-0.3` = A0.1d spot-check labels only, §9). |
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
| `PO-spot-checked (Q5)` | Caption number at one of the 16 locators the PO verified (issue #7 PO verdict, 2026-11-30; source-research README §2.1 "PO spot-check (Q5) result"). Applied per locator. It changes no grid value. |
| `PO-spot-checked (Q5-r2, audio)` | Caption number at an SRC-17 locator confirmed in the second-round audio check (issue #12 PO answer 5; source-research README §2.1). Applied per locator. It changes no grid value. |
| `attribution unconfirmed` | From TradingView pages SRC-26…SRC-28 (source-research README §3 Q17). |
| `APEX-PROPOSAL (no source value)` | Exploratory value proposed by this protocol. No source gives a number for this parameter. Allowed by PO answer Q4 with the constraints in §1.1. |
| `APEX-PROPOSAL (research proxy)` | An algorithmic stand-in for an assisted/manual MVP rule (Phase 1, Phase 2, Bull Flag). Research-only; **not a rule definition** and never a candidate rule engine (`00` §3.5, §3.9). |
| `APEX-PROPOSAL (research reading)` | A cited source rule whose application detail (timeframe, interpretation) the source does not state; this protocol picks one reading for research. The source stays cited next to it. |
| `APEX-PROPOSAL` (bare) | Used only as a section- or rule-level label for protocol design choices (windows, budget, cut-offs, cost model, reference-selection rule). No single parameter value in §3 or §5.5 carries the bare label. |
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
(auto-captions; `caption-unverified` in `pr-0.2`, `PO-spot-checked (Q5)` since `pr-0.3`) and, in the `pr-0.2` reading, internally inconsistent (DX-25: "at least 3 months" vs "typically 3 to
6 months as a minimum"). If the PO spot-check (source-research README §2.1) changes a caption number, the grid
is updated by a protocol version bump before #9 runs.

*A0.1d annotation (`pr-0.3`):* all of these figures are now `PO-spot-checked (Q5)` (issue #7 verdict items 3–6); no
number changed, so the grid is unchanged. Source readings per PO answers 1–3 on issue #12: 5–10 years = window over
which Phase 1 trend history is judged (D-001 input); ≥10 years = scan / universe filter (D-001 cross-reference only);
Phase 2 source minimum = 3 months, so SC-078 and SC-079 are consistent (DX-25 Phase 2 part) and SC-079 is proposed
SOURCE-CONFIRMED (claims.md §1). They remain cited search-space candidates, never defaults; D-001 / D-002 stay OPEN.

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
| Minimum price history before decision date (years) | 5 `[SC-078, rule, PO-spot-checked (Q5)]`; 10 `[SC-068 (scan filter), SC-078, rule, PO-spot-checked (Q5)]` | 2 | Cited candidates only (Q3). Note (claims.md §4): these are *history length*, not necessarily prior-trend duration. DX-25. A0.1d: per PO answers 1 and 3 (issue #12), 5–10 years is the Phase 1 evaluation window and ≥10 years a scan filter; values unchanged. |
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
| Minimum base duration (completed Monthly bars) | 3 `[SC-079 "at least 3 months", rule, PO-spot-checked (Q5), SOURCE-CONFIRMED proposal (A0.1d); SC-078 lower bound]`; 6 `[SC-078 "3 to 6 months as a minimum", upper bound, rule, PO-spot-checked (Q5)]`; 12 — `APEX-PROPOSAL (no source value)` | 3 | 3 and 6 are the two inconsistent caption figures (DX-25), kept separate (Q3). *A0.1d:* PO answer 2 (issue #12) reads them as consistent: the source minimum is 3 and 6 is the upper end of the typical minimum, not a hard floor. Grid and the §3.12 reference value are unchanged; flagged as an input for #9 grooming. 12 tests the qualitative claim "the longer the consolidation the bigger the breakout" (SC-005, SC-080, `example`; no value). Base examples 8 / 10 months / 13 years (SC-004, `example`) are not used as values. `00` §3.3 / §3.6 "3–6 months" is `[spec, not a source]` (DX-16). |
| Maximum base width (%) | 20, 35, 50 — `APEX-PROPOSAL (no source value)` | 3 | Even steps from tight to wide. No source gives a width (claims.md §4). |
| Number of boundary tests / shape | — | 0 | **Not researchable until PO supplies a range.** No source value, and `00` §3.6 keeps it "if the algorithm is approved". |

### 3.3 Phase 3 — Breakout (D-003)

Monthly breakout above `base_high` of a qualifying base (§3.2), evaluated on completed Monthly bars only.

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Breakout price basis | `close` above `base_high`; `high` above `base_high` | 2 (categorical) | `close`: daily breakouts are close-based in the source `[SC-022, rule]`, but SC-022 is about daily entries; on Monthly it is `APEX-PROPOSAL (research reading)`. `high`: `APEX-PROPOSAL (no source value)`, included as the contrast case. |
| Breakout buffer above `base_high` (%) | 0, 1, 3 — `APEX-PROPOSAL (no source value)` | 3 | 0 = no buffer; 1 and 3 test whether small and moderate buffers filter fake breakouts. `00` §3.7: buffer not published. |
| Number of consecutive Monthly closes above level | 1, 2, 3 — `APEX-PROPOSAL (no source value)` | 3 | Not published for Monthly (claims.md §4). SC-081 "second or third breakout signal" (`PO-spot-checked (Q5-r2, audio)`) is about daily signals and is used in §3.4, not here. |
| Volume confirmation: breakout-month volume / mean of prior 6 Monthly volumes | off, 1.0, 1.5 — `APEX-PROPOSAL (no source value)` | 3 | No source gives a breakout-volume rule; the "volume increasing" items (SC-044, SC-051, SC-053) are scanner filters. `off` included. Volume only where valid for the instrument (`00` §3.7). |
| New all-time high required at breakout | off; on `[SC-067, rule]` | 2 (categorical) | SC-067: Phase 3 → 4 "needs to be hitting new record highs" (SOURCE-CONFIRMED qualitative). Whether it is part of the Phase 3/4 definition is open (D-003, D-004). |
| Breakout bar strength: close location `(close − low) / (high − low)` minimum | off, 0.5, 0.75 — `APEX-PROPOSAL (no source value)` | 3 | SC-020 / SC-076 (`rule`): a strong breakout closes "near the high"; no threshold. 0.5 = upper half, 0.75 = upper quarter. |
| Invalidation (Phase 3 → Phase 2) | Monthly close back below `base_high` `[SC-007 "drops back into Phase 2", rule — concept]`; Monthly close below base midpoint — `APEX-PROPOSAL (no source value)` | 2 (categorical) | SC-007 confirms the fake-breakout concept, not the exact level. |
| Retest rule (`01` §6: pullback to the breakout level before entry) | — | 0 | **Not researchable until PO supplies a range.** Source gives the sequence only: "wait for a pullback to retest the breakout point and then enter on the next breakout" `[SC-070, rule; SC-018]`. No source gives a retest tolerance (how close to the breakout level counts as a retest), a timing window, or a Monthly-level retest (claims.md §4; SC-070 open item "Retest tolerance, timing"). Whether a retest/pullback entry is in MVP scope is open (DX-22 b). Related rows: §3.4 "Pullback entries" (not searched) and §3.5 (retest inside the bull-flag sequence). |

### 3.4 Phase 4 confirmation vs entry trigger (D-004, D-007)

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Phase 4 confirmation event (candidate definitions, compared by outcome only) | **A**: Monthly breakout (§3.3) + completed Weekly/Daily SMA checklist (M-007, M-008; SC-013…SC-015) + a Daily bull flag that confirms the breakout `[SC-010, AMBIGUOUS; SC-021]`; **B**: Monthly breakout + completed Weekly/Daily SMA checklist; bull flag treated only as a separate `EntrySetup` (`00` §3.9) | 2 (categorical) | The two readings of SC-010 / DX-03 (source-research README §3 Q6). The backtest compares outcomes; it does not decide which is the 4PS definition (D-004 is a PO definition). |
| Daily breakout signal count before entry | 1 — `APEX-PROPOSAL (no source value)` (first signal; M-009 does not specify a count); 2, 3 `[SC-081, rule, PO-spot-checked (Q5-r2, audio)]` | 3 | SC-081: "wait for the second or the third breakout signal". What a "signal" is: DX-22 (a); research uses a Daily close above the prior 20-day high as the signal, `APEX-PROPOSAL (research proxy)`, form per SC-101 `[attribution unconfirmed]`. |
| Entry offset above breakout-bar high (fraction of the breakout bar's high − low range) | 0 `[SC-021, rule]`; 0.1, 0.25 — `APEX-PROPOSAL (no source value)` | 3 | Offset form "% of the range of the breakout bar" `[SC-101, rule, attribution unconfirmed]`, value not stated; "a few points" `[SC-082, rule]` has no unit. |
| Fill model | stop order at trigger, filled at `max(trigger, open)` on the next bar(s) (gap-aware); next-bar open after a Daily close above trigger — both `APEX-PROPOSAL (no source value)` | 2 (categorical) | `00` §12.1 requires a configurable entry fill; both avoid same-close fills (§6). |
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
| Expiry / invalidation | uses §3.4 trigger expiry; flag invalid on a Daily close below the flag low — `APEX-PROPOSAL (no source value)` | — | Shared with §3.4 to avoid a second expiry grid. |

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
| ATR multiplier | 2, 3, 4 `[SC-024 range]`; 4 also `[SC-025, SC-102, SC-071 "at least a 4X", PO-spot-checked (Q5)]`; 5, 6 — `APEX-PROPOSAL (no source value)` | 5 | 5 and 6 explore SC-071 "regularly … greater than four" (SRC-15 07:53, `caption-unverified`; not in the spot-check), which gives no value. Period × multiplier combinations that are not one of S-1…S-3 are `APEX-PROPOSAL (no source value)` as combinations. |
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
| Exit model | (1) ATR trail only `[SC-026]`; (2) Daily SMA50 breach only `[M-013 as written; source questioned, DX-02 — no reached source]`; (3) Donchian 20-day low trail `[SC-083, SC-084, rule, PO-spot-checked (Q5) at SRC-17 20:47 and PO-spot-checked (Q5-r2, audio) at 21:13 / 22:03 / 24:07; Daily timeframe source-stated; DX-20]`; (4) first of ATR trail or SMA50 breach; (5) first of ATR trail or Donchian 20 low | 5 (categorical) | (4) and (5) are combinations: `APEX-PROPOSAL (no source value)` (each component is cited; the combination is not). The 100 SMA and Donchian 55 (SC-088) are named in the source only as other people's methods (`example`, "not a rule") and are not searched. |
| SMA50 breach: consecutive Daily closes below SMA50 | 1, 2, 3 — `APEX-PROPOSAL (no source value)` | 3 | Applies to models (2), (4). |
| Donchian period (Daily bars) | 20 `[SC-083, PO-spot-checked (Q5)]` | 1 (fixed) | A0.1d: Daily bars are source-stated (SC-083; SRC-17 18:51). |
| Donchian breaks before exit | 1 — `APEX-PROPOSAL (no source value)`; 2 `[SC-084, rule]` | 2 | Applies to models (3), (5). What counts as a break: Daily close below the channel low, `APEX-PROPOSAL (no source value)` (SC-084 leaves it open). |
| ATR component in (1), (4), (5) | the five source presets S-1a…S-3 (§3.6) | 5 | Exit block reuses source presets only, not the exploratory cross grid. |
| `STRUCTURE_SUPPORT` / key-level tightening | — | 0 | **Not researchable until PO supplies a definition** (SC-029 no source; SC-074, SC-090 "key levels" undefined). |

### 3.8 Risk caps and add-ons (D-010, D-011)

Portfolio-level simulation. Field mapping follows `00` §9.3; which published cap maps to which field is
AMBIGUOUS (DX-04) — the grid tests the cited values in each field without deciding the mapping.

| Parameter (field) | Values | Points | Rationale |
|---|---|---|---|
| `risk_per_leg_pct` | 0.5 `[SC-033, rule]`; 1 `[SC-035, rule; SC-036, example]`; 2 `[SC-033, SC-037, SC-038, SC-039, rule]` | 3 | Endpoints and the 1% leg figure, kept separate. |
| `max_campaign_risk_pct` (per stock, all legs) | 1 `[SC-035 "never … more than 1% per stock", rule]`; 2 `[SC-038 "2% per investment", rule — mapping AMBIGUOUS, DX-04]` | 2 | Combinations with `risk_per_leg_pct` > `max_campaign_risk_pct` are invalid and skipped. |
| `max_portfolio_open_risk_pct` | 10 `[SC-033 "max risk allocation 10%–20%", rule]`; 20 `[SC-033; SC-038 "20% across all investments", rule; SC-072, PO-spot-checked (Q5)]` | 2 | Whether "max risk allocation" equals "20% across all investments" is open (DX-04). |
| New risk opened per day, max (`daily_loss_limit_pct` reading) | 2, 6 `[SC-033 "Risk per day: 2% to 6%", rule]`; 4 — `APEX-PROPOSAL (no source value)`, interior point of the cited range | 3 | The meaning of "risk per day" (new risk vs loss limit) is AMBIGUOUS; research reads it as a cap on new risk opened per day, `APEX-PROPOSAL (research reading)`. |
| Add-on trigger | none (control, `APEX-PROPOSAL (no source value)`); breakout above the previous leg's 1:1 R target level `[SC-030, rule; SC-073, caption-unverified]`; subsequent bull flag in Phase 4 `[SC-031, rule]` | 3 (categorical) | DX-10: two triggers, possibly compatible; tested separately. |
| Add-on leg risk | 1% `[SC-030, SC-035, rule]` | 1 (fixed) | |
| Previous leg's stop → its entry when the add-on triggers | on `[SC-030, rule]` | 1 (fixed) | Gap/slippage still applies (`00` §9.2). |
| Risk tier by trend stage (lower risk early in Phase 4) | — | 0 | Not researchable until PO supplies a mapping (SC-034, no measure). |

### 3.9 Market regime (D-012)

Benchmark: S&P 500 (SC-042). Policy simulated: block new long entries when the regime is not bull. A warning-only
policy has no effect in a backtest and equals the `none` row.

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Regime method | none (control); S&P 500 close vs **weekly** SMA200 `[SC-063, SRC-20, rule, caption-unverified]`; S&P 500 close vs **daily** SMA200 — timeframe unspecified in `[SC-063, SRC-14 / SRC-21]`, daily reading `APEX-PROPOSAL (research reading)`; breadth (share of universe above Daily SMA200) `[SC-064, rule — no cut-off]`; all three timeframes (M/W/D) bearish → stop `[SC-065, rule, caption-unverified]`, with "bearish" defined below | 5 (categorical) | DX-27. The proprietary trend filter (SC-098, SC-103; DX-28) is not implementable from sources and is not searched. |
| "Bearish" per timeframe for the SC-065 method | S&P 500 bearish on a timeframe ⇔ the latest **completed** bar of that timeframe closes below its SMA200 on the same timeframe (Monthly close < Monthly SMA200; Weekly close < Weekly SMA200; Daily close < Daily SMA200). New long entries are blocked only while all three are bearish. — `APEX-PROPOSAL (research proxy)` (no source value) | 1 (fixed) | SC-065 gives the three-timeframe stop condition but defines "bearish" only through the proprietary trend filter, which is excluded (DX-28). The one stated component of that filter is "price above the 200 week simple moving average" `[SC-065, caption-unverified]`; the proxy applies the same close-vs-SMA200 test to each timeframe. It is not a definition of the author's filter. Monthly SMA200 needs ≥ 200 completed Monthly benchmark bars before the first decision date (data from 1983-05 or earlier for 2000-01); if the snapshot lacks them, this method is reported `unknown` and not run — no shorter SMA is substituted. |
| Breadth cut-off x: bull if share above ≥ x %, bear if ≤ (100 − x) %, else sideways | 50, 60, 70 — `APEX-PROPOSAL (no source value)` | 3 | SC-064 gives no percentage; lead L15's 42–56% was not found in sources. Applies to the breadth method only. |
| Monthly prior-year high/low bias (pyHL) as an extra filter | off; on `[SC-091, rule]` | 2 (categorical) | Calendar previous year, `APEX-PROPOSAL (research reading)` (rolling vs calendar open, DX-26). Relates to M-001 / D-001; tested here because it is a stand-aside condition. |

### 3.10 Data basis (D-006)

| Parameter | Values | Points | Rationale |
|---|---|---|---|
| Price series for signals and indicators | split-adjusted OHLC; split- and dividend-adjusted OHLC — `APEX-PROPOSAL (no source value)` | 2 (categorical) | Sensitivity only. One mode per run, for all OHLC and indicators; never mixed (`02` §4, §7.1). Close of the completed bar is the price basis for checks (`00` §3.2; DX-17). |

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
| D Data basis | D-006 | 2 | ≤ 11 | The non-reference mode (split-adjusted) on the reference configuration (1) and on the final shortlist of ≤ 10 (§4.2) — 1 + 10 = 11. The reference mode for these configurations is already counted in its block. |
| K Cost sensitivity | — (`cm-0.1`, §5.5) | 2 | ≤ 22 | Reference configuration and final shortlist (1 + 10 = 11) re-run at 0× and 2× costs (§5.5): 11 · 2 = 22. |
| H Reproducibility check | — (§6.1) | 1 | 1 | Second run of the reference configuration to compare output hashes (§6.1). |
| **Total** | | | **≤ 785** | 90 + 126 + 108 + 243 + 45 + 35 + 90 + 14 + 11 + 22 + 1 = 785 |

Counting notes: a run = one configuration × one data mode × one cost multiplier over the development period;
every block counts its own reference run, so the total is an upper bound (the shared reference is counted more
than once). Walk-forward folds (§4.3) re-use the same runs split by window and do not add runs.

**Budget rule (`APEX-PROPOSAL`):** at most **800 evaluated runs** in #9 across all blocks (blocks D, K and H
included), all on the development period only. The out-of-sample hold-out (§4.3) is touched **once**, by at most **10** shortlisted
configurations. Any extension of a grid or the budget needs PO approval and a protocol version bump *before*
the extra runs. #9 reports the number of configurations actually evaluated next to every result (multiple-testing
disclosure, §5.4).

### 3.12 Reference configuration (research anchor — not a default)

Fixed before any run so that blocks can be evaluated one at a time. Choosing it says nothing about which value
is right. **Selection rule (`APEX-PROPOSAL`)**, applied in this order; the rule code is given for every value:

- **N — neutral:** a parameter that adds an optional filter, extra confirmation, add-on or regime gate on top of
  the base event takes the value that adds nothing (`off`, `none`, buffer 0, 1 close, 1 signal, definition B
  without the bull-flag requirement). The block then measures what the filter adds.
- **S — single cited:** otherwise, if exactly one value or option of the grid is cited, that value.
- **M — middle:** otherwise, for a numeric grid, the middle grid point; with an even number of points, the upper
  of the two middle points.
- **K — categorical, stated reason:** otherwise (categorical with zero or several cited options) the option and
  its reason are written in the row.

| Block | Reference values (rule) |
|---|---|
| P1 | history 10 y `[SC-068, SC-078]` (M, 2-point grid 5 / 10 → upper); move 50 % (M); duration 12 (M); drawdown 35 % (M); smoothness off (N) — move, duration, drawdown, smoothness are `APEX-PROPOSAL (no source value)` |
| P2 | duration 6 `[SC-078]` (M of 3 / 6 / 12); width 35 % (M, `APEX-PROPOSAL (no source value)`) |
| B | `close` (S: the only option with a citation, SC-022); buffer 0 (N); 1 close (N); volume off (N); ATH off (N — SC-067 "on" is the cited alternative and is evaluated in the block); strength off (N); invalidation below `base_high` `[SC-007]` (S) |
| C | definition B (N); signal count 1 (N); offset 0 `[SC-021]` (S, also N); fill: stop order, gap-aware (K: the more conservative of two uncited fills — it never fills below the trigger); expiry 10 (M) |
| F | pole 10 bars (M), gain 10 % (M), retracement 50 % (M), flag 10 bars (M), volume off (N) — `APEX-PROPOSAL (no source value)`; used where definition A or the bull-flag add-on trigger needs a flag |
| S | ATR(7) (M of 5 / 7 / 15) × 4 (M of 2…6) = source preset S-2 `[SC-025, example]`; Wilder (K: the conventional ATR definition, `APEX-PROPOSAL (no source value)`); daily cadence (K: same timeframe as the Daily ATR, SC-087); highest close (K) and Daily close trigger (K): both use the completed-bar close basis of all checks (`00` §3.2, DX-17) |
| X | ATR trail only `[SC-026, rule]` (K: the only cited exit model from a reached source without a caption or attribution flag; SMA50 has no reached source, DX-02; Donchian was `caption-unverified` in `pr-0.2`). *A0.1d annotation: basis superseded by A0.1d check; revisit in #9.* The Donchian locators are now PO-spot-checked (SC-083, SC-084); the choice itself is unchanged in `pr-0.3`. |
| R | leg 1 % `[SC-035]` (M of 0.5 / 1 / 2); campaign 2 % `[SC-038, mapping AMBIGUOUS]` (M, 2-point grid 1 / 2 → upper); portfolio 20 % `[SC-033, SC-038]` (M, 2-point grid 10 / 20 → upper); daily new risk 4 % (M of 2 / 4 / 6; interior point, `APEX-PROPOSAL (no source value)`); add-on none (N) |
| G | regime method none (N); pyHL off (N) |
| D | split- and dividend-adjusted (K: the only mode in which dividends enter P&L, §5.5) |

## 4. Windows and validation design

**Everything in this section is `APEX-PROPOSAL — PO approval required before any run`.** Dates assume the data
option in §7 can deliver them; #9 records the actual coverage in the run manifest (§6.2) and applies the
derivation rules in §4.5 if it cannot.

### 4.1 Research universe and benchmark

- **Universe U0:** US common stocks that are current constituents of the S&P 500 and S&P MidCap 400 on the
  snapshot date (constituent list source and date recorded in the manifest). This is **survivorship-biased** by
  construction (§7); results are labelled "optimistic, survivorship-biased".
- **Point-in-time eligibility on each decision date** (computed only from data up to that date):
  minimum price history per §3.1; average daily volume over 1 million `[SC-046, SC-051, SC-053, rule;
  averaging window 50 Daily bars = APEX-PROPOSAL (no source value)]`; price above the Daily SMA200
  `[SC-051, SC-053, rule, PO-spot-checked (Q5) at SRC-12 05:24 / SRC-13 02:46]`; the "1 million" at SRC-12 05:34 /
  SRC-13 02:48 stays `caption-unverified` (SC-046 is the text source for it). These scanner filters have no canonical D-xxx
  (source-research README §3 Q8); they build the research universe only.
- **Benchmarks:** (1) S&P 500 total-return index or the closest available proxy, recorded in the manifest;
  (2) equal-weight buy-and-hold of U0 (same survivorship bias as the strategy, so the *difference* is less biased
  than the absolute return).
- Instruments and benchmark use the same exchange calendar; holidays are not missing bars (`02` §5).

### 4.2 Periods

| Period | Dates (proposal) | Use |
|---|---|---|
| Warm-up | data start (target 1990-01 or earlier) → 1999-12 | Indicator and history warm-up only (SMA200 Daily ≈ 10 months, SMA200 Weekly ≈ 4 years, Phase 1 history up to 10 years `[SC-068]`). No signals are scored. Instruments without enough history simply become eligible later (§3.1). |
| Development | 2000-01 → 2017-12 | All grid evaluation (§3.11) and walk-forward folds (§4.3). Covers the 2000–02 and 2008–09 bear markets and the 2010s bull market. |
| Out-of-sample hold-out | 2018-01 → last completed month before the snapshot date | Touched **once**, after the PO freezes a shortlist of ≤ 10 configurations from development results. Includes 2018 Q4, 2020 and 2022 drawdowns. Never used for selection; if it is opened early, it is burned and reported as such. |

### 4.3 Train / validation / out-of-sample / walk-forward

- **Daily-level blocks (C, F, S, X, R, G, D):** walk-forward inside the development period with an **expanding
  train window** from 2000-01 and **2-year validation windows**: 2008–09, 2010–11, 2012–13, 2014–15, 2016–17
  (5 folds). In each fold, "train" = all development data before the validation window; the configuration ranked
  best on train is recorded and its validation result is reported. The concatenated validation results are the
  walk-forward (out-of-fold) result.
- **Monthly-level blocks (P1 × P2, B):** Monthly events are too few for 2-year folds (§4.4). Use **3 folds with
  4-year validation windows**: 2006–09, 2010–13, 2014–17, expanding train from 2000-01; plus a
  **cross-sectional split** (instruments assigned to two halves by a fixed hash of the instrument id) reported
  alongside.
- **Purge / embargo:** an event belongs to the window of its decision timestamp. A train-window trade still open
  at the train end is marked to market at the train end for selection, and its later bars are not used for
  selection. Embargo = no train event may have its decision timestamp inside the validation window.
- **Out-of-sample:** §4.2. Reported once, with the same metrics, for the frozen shortlist.
- **Frozen parameters:** each run uses one immutable parameter set and protocol version (`01` §7, `04` §4); no
  parameter changes during or after a run.

### 4.4 Monthly-timeframe sample-size limits

The 4PS phases live on Monthly bars. One instrument has only about 12 Monthly bars a year (~216 in the
development period), and typically few complete Phase 2 → Phase 3 sequences. Therefore:

1. **Pool across instruments; never tune per instrument.** The unit of analysis for Monthly blocks is the event
   (base, breakout, failed breakout), pooled across U0.
2. **Minimum sample rule (`APEX-PROPOSAL`):** a metric is reported for a configuration × window only if it has
   **≥ 30 events**; otherwise the cell is reported as `insufficient sample`, never as pass or zero. Event counts
   are reported for every cell.
3. **Uncertainty:** 95 % intervals by bootstrap resampling **by instrument** (all events of one instrument kept
   together), so one stock with many events cannot dominate.
4. **Overlap:** events from the same instrument whose base windows overlap are counted once (first qualifying
   event), so a long base does not create many correlated events.
5. **Longer folds** for Monthly blocks (§4.3) and the cross-sectional split as a second check.
6. **Golden-fixture link:** Monthly examples named in sources (APH, Gold, Cocoa — SC-002, SC-004) are not
   outcome evidence; they may become golden fixtures only after real data is loaded and dated (`00` §12.3).

### 4.5 Rules for deriving dates when data differs

If the data option cannot reach 1990: warm-up = first 10 years of available data; development = from the end
of warm-up to 7 years before the snapshot; hold-out = the last 7 years; validation windows split the development
period into folds of equal length (2 years Daily, 4 years Monthly), latest fold ending at the development end.
If the development period is shorter than 12 years, Monthly blocks are reported as exploratory only.

## 5. Metrics and robustness

### 5.1 Two evaluation levels

- **Event study** (blocks P1 × P2, B, F): for each detected event, forward returns at 3, 6, 12 months
  (Monthly blocks) or 20, 60 Daily bars (F) — horizons `APEX-PROPOSAL (no source value)` — from the next tradable price, Phase 3 → Phase 2 failure rate, MFE and
  MAE over the horizon, event count, hit rate vs benchmark. No sizing, no portfolio.
- **Trade / portfolio simulation** (blocks C, S, X, R, G, D): event-driven replay (`00` §12.1) with sizing per
  `00` §9.2 and the reference risk caps unless the block varies them.

### 5.2 Reported metrics (`00` §12.2)

Every portfolio run reports, net of costs and also gross:

| Group | Metrics |
|---|---|
| Return | CAGR, total return, volatility, Sharpe and Sortino (risk-free rate and annualisation stated) |
| Risk | max drawdown and its duration, worst month, portfolio open risk (heat) over time |
| Trade | expectancy (in R and %), profit factor, win/loss distribution, average win / loss, holding period distribution |
| Excursion | MAE / MFE per trade (in R and %) |
| Execution | stop slippage (fill vs stop level, in R and bps), entry slippage, count of gap fills |
| Exposure / activity | exposure (% of time and % of capital invested), turnover, number of trades, number of concurrent positions |
| Campaign | campaign vs leg contribution (P&L of initial legs vs add-on legs) |
| Benchmark-relative | excess CAGR vs both benchmarks (§4.1), beta, correlation, relative max drawdown |
| Sample | number of events / trades / instruments, `insufficient sample` cells, number of configurations evaluated |

Pre-registered **primary objective** (`APEX-PROPOSAL`): net expectancy in R per trade for trade blocks, and
CAGR / max drawdown (net) for portfolio blocks; for event blocks, median 12-month forward excess return vs
benchmark (1). Every other metric is reported, not optimised.

### 5.3 Robust plateau vs single best point

All cut-offs here are `APEX-PROPOSAL`.

- **Neighbourhood:** configurations one grid step away in exactly one numeric parameter (categorical switches
  are not neighbours).
- **Plateau:** a configuration is *robust* if (a) its primary objective is within **20 % (relative) or within
  its 95 % bootstrap interval** of the block's best, (b) at least **75 % of its neighbours** also meet (a), and
  (c) its primary objective has the same sign in **at least 4 of 5** Daily folds (2 of 3 Monthly folds).
- **Isolated peak:** the best configuration that fails (b) or (c) is flagged `isolated peak` and is not offered to
  the PO as a candidate value; its plateau neighbours are offered instead, if any.
- Report a heat map per pair of numeric parameters for every block, so the PO sees plateau shape, not a number.

### 5.4 Instability, concentration, multiple testing

All cut-offs here are `APEX-PROPOSAL`.

- **Parameter instability:** Spearman rank correlation of configuration rankings between consecutive folds;
  flag `unstable` if < **0.3**. Also flag when the train-best configuration of a fold ranks below the median in
  its validation window.
- **Return concentration:** share of net P&L from the top 5 instruments and from the top 10 % of trades; flag
  `concentrated` if the top 5 instruments give > **50 %** of net P&L. Report results with the top 1 and top 5
  instruments removed.
- **Regime dependence:** report results split by benchmark regime (bull / bear by S&P 500 vs Weekly SMA200,
  SC-063) as a diagnostic only.
- **Multiple testing:** every result carries the number of configurations evaluated in its block and in total;
  no result is described as proof of an edge (`00` §12.2). #9 may add a deflated-Sharpe style adjustment and
  must say which.

### 5.5 Costs, spread, slippage, corporate actions (cost model `cm-0.1`, `APEX-PROPOSAL`)

Versioned: the cost-model id is in every manifest; a change makes a new id.

| Item | `cm-0.1` value | Sensitivity runs |
|---|---|---|
| Commission | 0.05 % of notional per side (`APEX-PROPOSAL (no source value)`) | 0 and 2× |
| Half-spread | 5 bps per side (`APEX-PROPOSAL (no source value)`) | 2× |
| Entry slippage | 10 bps beyond trigger / open (`APEX-PROPOSAL (no source value)`) | 2× |
| Stop slippage | fill at `min(stop, open)` on gaps, then 10 bps further (`APEX-PROPOSAL (no source value)`) | 2× |
| Borrow / short costs | not applicable (long only; D-013 `no`) | — |
| Corporate actions | signals and indicators on one adjustment mode per run (§3.10); splits applied to price and volume consistently (`02` §4); dividends: included in P&L only in the split- and dividend-adjusted mode; price-return only otherwise, and labelled so | both modes on the reference and shortlist (block D) |
| Delisting / mergers | not present in U0 (survivorship, §7); stated in every report | — |

Sensitivity: the reference configuration and the final shortlist are re-run at 0× and 2× costs on the
development period (block K, §3.11); a plateau that
disappears at 2× costs is flagged `cost-sensitive`.

## 6. Backtest integrity

### 6.1 Checklist

| `04` §2 / `02` item | Protocol rule |
|---|---|
| No future bar access (`04` §2 Backtest) | Event-driven replay: at decision time t the strategy sees only bars with `bar_end ≤ t`. Indicators, bases, universe filters and regime are computed from that slice. Automated check in #9: re-run on data truncated at t gives the same decision. |
| No same-close fill (`04` §2 Backtest; `00` §12.1) | A signal known only after a bar's close fills no earlier than the next bar (open or stop trigger, §3.4); never at the close that produced it. |
| Completed-bar-only indicators (`02` §5; `00` §3.2) | Monthly / Weekly / Daily indicators and checks use completed bars only; the current partial Monthly / Weekly bar is never used. SMA(N) is `null` before N valid bars; SMA200 needs 200 bars (`02` §5). |
| No mixing of raw and adjusted series (`02` §4–5; D-006) | One adjustment mode per run for all OHLC, volume and indicators; the mode is in the manifest; a run that finds mixed inputs fails. Raw prices are never combined with adjusted indicators. |
| Point-in-time fundamentals (`04` §2 Backtest) | No fundamentals are used (D-014 `no`). Any later use requires publication timestamps. |
| Delisted stocks and historical universe membership (`04` §2 Backtest) | Not available in the proposed free data (§7). U0 is current constituents → survivorship-biased; every report says "optimistic, survivorship-biased" and judges robustness, not absolute returns (PO answer Q1). Option B in §7 would remove this limit. |
| Costs and slippage documented and versioned (`04` §2 Backtest, §4) | Cost model `cm-0.1` (§5.5), id in the manifest. |
| Identical snapshot → identical output (`04` §2 Backtest; Gate 7) | Data snapshot is frozen and hashed; code version, parameters and seed in the manifest; #9 re-runs at least the reference configuration twice and compares output hashes. Any randomness (bootstrap) uses the manifest seed. |
| Missing / stale / invalid bars (`04` §2 Data) | Data-quality report per snapshot (§7.3). A bar with status other than `valid` makes every dependent indicator / check `unknown`; `unknown` never passes and produces no signal (`01` §4). Counts are reported. |
| Calendar alignment (`02` §5) | Instrument and benchmark aligned on the exchange calendar; holidays are not missing bars. |
| Strategy profile / parameters frozen per run (`00` §12.1; `01` §7) | Parameter set and protocol version are immutable for a run. |
| No synthetic data as history (`AGENTS.md`; `04` §3) | Synthetic series may test the sandbox code only and are labelled synthetic; never reported as results. |
| No mock fallback (`02` §6) | A data fetch failure stops the snapshot build; it is never filled with mock or interpolated data. |

### 6.2 Run manifest

Every run writes a manifest next to its results. Required fields:

| Field | Content |
|---|---|
| `run_id` | unique id (ULID) |
| `protocol_version` | e.g. `pr-0.1`; plus the PO approval reference (issue/PR comment) |
| `strategy_profile_version` | research profile id the parameter set belongs to (research-only, never a product profile) |
| `block`, `parameter_set` | block id (§3.11) and the full parameter dict, including fixed values |
| `data_snapshot_id`, `data_snapshot_hash` | id and sha256 of the frozen dataset (all files) |
| `data_provider`, `provider_version` | source and library / API version used to fetch |
| `adjustment_mode` | `split` or `split+dividend` (§3.10) |
| `as_of` | snapshot fetch timestamp (UTC) and last completed bar per timeframe |
| `universe_id` | U0 definition, constituent list source and date |
| `benchmarks` | benchmark ids |
| `periods` | warm-up, development, folds, hold-out dates actually used |
| `cost_model_id` | e.g. `cm-0.1` |
| `code_version` | git commit of the sandbox code, dirty flag |
| `environment` | Python version and `uv.lock` hash |
| `seed` | random seed for bootstrap / any randomness |
| `data_quality` | counts of `missing`, `stale`, `invalid`, `revised` bars; excluded instruments |
| `label` | `RESEARCH — optimistic, survivorship-biased; not product data` |
| `output_hash` | hash of the result files (for the reproducibility check) |

## 7. Data and sandbox options brief (D-017)

PO answer Q1 already chose the research data source and environment at G1: **local `research/` uv sandbox with
free data (yfinance or similar)**, recorded as **new decision D-017 "Research data source & environment"**,
separate from D-015 (production vendor). This brief keeps the options and caveats for the record and states the
mandatory caveats. D-017 is **not** written into `06-DECISIONS-TEMPLATE.md` by this task (issue #5 allows only
`docs/parameter-research/**` and the `05` entries); recording it is a follow-up for the PO / a decision task.

Facts about specific providers below are caveats **to verify in #9** at snapshot time; this task did no new
source research.

| | **Option A — local `research/` uv sandbox + free data (e.g. yfinance)** — `APEX-PROPOSAL`; PO-selected at G1 (D-017) | Option B — local sandbox + paid survivorship-free research dataset (vendor TBD) | Option C — wait for EPIC C / D / J (production data, SMA/ATR engines, replay) |
|---|---|---|---|
| Licensing | Unofficial access to a free web data source; personal research only; never shown, stored or exported as product data (PO answer Q1). Terms to be checked in #9. | Paid licence; terms for personal research and derived results to be checked. | Governed by D-015 and K10.1 licensing review. |
| Survivorship / delisting | **No delisted names**, no historical index membership → survivorship bias; results "optimistic, survivorship-biased"; judge parameter robustness, not absolute returns (PO answer Q1). | Can include delisted names and historical membership (if the vendor provides them) → closer to `04` §2 Backtest. | Depends on the D-015 vendor (J9.3). |
| History depth | Typically decades of Daily bars for long-listed US stocks; varies per name; recorded per instrument. | Vendor-dependent. | Vendor-dependent. |
| Adjustment | Provider-computed split / dividend adjustment, recomputed retroactively when new actions occur → snapshot must be frozen; adjustment mode chosen per run (§3.10). | Usually explicit raw + adjustment factors. | C2.4 corporate-action model. |
| Data quality | Occasional bad / missing bars and revisions; quality report required (§7.3). | Usually better; still checked. | C2.5 quality service. |
| Reproducibility | Only via a frozen, hashed local snapshot; re-fetching later gives different data. | Frozen snapshot; vendor versioning helps. | C2.6 point-in-time snapshots. |
| Effort / timing | Small; can start right after this protocol is approved. | Small + procurement. | Blocks parameter evidence until late in the backlog (J9.x is at the end). |
| Impact on D-015 | None; D-015 stays about the production vendor. | Could inform D-015 evaluation, but is a separate choice. | Requires D-015 first. |

**Mandatory rules for Option A (PO answer Q1, `02` §4, `07` §8):**

- Sandbox code in `research/` is **throwaway**: never imported into `domain/` or any production code; no
  production module imports from `research/`.
- All research data and results are labelled **research-only** (`RESEARCH` mode, `00` §13.1), with
  source/provider id, instrument id, bar end, ingestion timestamp, timeframe, adjustment mode, quality status and
  provenance (`02` §4). They are never canonical and never presented as product or real-time data.
- No mock or synthetic data presented as history; no mock fallback on fetch failure.
- Every report carries "optimistic, survivorship-biased".

### 7.1 Research data requirements (any option)

source/provider id; instrument id and symbol; timeframe (`1d`, `1w`, `1mo` — Weekly and Monthly built from Daily
by the sandbox with the exchange calendar, or fetched, stated in the manifest); bar start/end and exchange
timezone; OHLCV; adjustment mode; as-of snapshot timestamp; quality status per bar (`valid`, `provisional`,
`stale`, `missing`, `revised`, `invalid`); research-only label.

### 7.2 Option C note

Option C stays available as a later re-run: once EPIC C/D/J exist, #9's frozen configurations can be re-run on
production-grade, point-in-time data to check that the research conclusions survive (Gate 7, `04` §5).

### 7.3 Missing / stale / invalid research data

Before any run, the snapshot gets a quality report. Checks (all thresholds `APEX-PROPOSAL`):

- **missing:** expected exchange session without a bar;
- **stale:** unchanged OHLC and zero volume for ≥ 5 consecutive sessions;
- **invalid:** non-positive price, `high < low`, open/close outside [low, high], negative volume;
- **suspect jump:** close-to-close move > 50 % not explained by a recorded split → `invalid` until reviewed;
- **duplicate / out-of-order** bars;
- **revised:** a bar that differs between two fetches of the same snapshot build.

Any non-`valid` bar makes dependent indicators and checks `unknown`, which **never counts as pass** (`01` §4,
`04` §2 Data). Instruments with more than 1 % non-`valid` bars in the development period are excluded and listed.
All counts go into the manifest and the report.

## 8. Open items for the PO before #9 runs

1. Approve or edit the search space (§3), the budget (§3.11) and the reference configuration (§3.12).
2. Approve windows and folds (§4), the minimum-sample rule (§4.4), robustness cut-offs (§5.3–5.4) and cost model
   `cm-0.1` (§5.5).
3. Approve universe U0 and benchmarks (§4.1).
4. Spot-check the caption numbers used as candidates (SC-068, SC-078, SC-079, SC-071, SC-081, SC-083) — any change
   updates the grid by a protocol version bump.
   *A0.1d (`pr-0.3`):* done. SC-068, SC-078, SC-079, SC-071 (07:40) and SC-083 (20:47) are `PO-spot-checked (Q5)`
   (issue #7 verdict). SC-081 was not in the 15-item spot-check list; it, SC-083 21:13 / 22:03 and SC-084 were
   confirmed in the second-round audio check, `PO-spot-checked (Q5-r2, audio)` (issue #12 PO answer 5).
   No number changed, so no grid value changed. SC-071 07:53 ("greater than four") stays `caption-unverified`.
5. Record D-017 in `06-DECISIONS-TEMPLATE.md` (follow-up; not done here).
6. Optional: PO confirmation of SRC-26 attribution (source-research README §3 Q17) changes the label on ATR 15 × 4
   (S-3) and the % of range entry offset form only; it does not change the grid.

## 9. Change log

| Version | Date | Change |
|---|---|---|
| `pr-0.1` | 2026-11-30 | Initial draft for PO review (A0.6, issue #5). |
| `pr-0.2` | 2026-11-30 | QA notes 1–5 on PR #10: §3.12 selection rule restated (N / S / M / K) and applied to every value (P2 duration 3 → 6, ATR(5) → ATR(7) = preset S-2, daily new risk 6 → 4, campaign 1 → 2, ATH on → off); §3.11 budget adds blocks K (cost sensitivity, 22) and H (reproducibility re-run, 1) and corrects block D to 11, total 761 → 785 (cap 800 unchanged, counted in runs); §3.9 research-proxy definition of "bearish" per timeframe for SC-065; §3.3 explicit retest-rule row (not researchable until PO supplies a range); bare `APEX-PROPOSAL` on single values replaced by a qualified label, legend in §1. No threshold accepted, no M-xxx upgraded, no D-xxx closed. |
| `pr-0.3` | 2026-11-30 | A0.1d (issue #12): labels only; grid, budget, windows and reference configuration unchanged. Caption labels re-marked per locator to `PO-spot-checked (Q5)` (issue #7 PO verdict) or `PO-spot-checked (Q5-r2, audio)` (issue #12 PO answer 5) in §1 legend, §1.2, §3.1, §3.2, §3.3, §3.4, §3.6, §3.7, §3.8, §4.1; §3.2 SC-079 SOURCE-CONFIRMED proposal noted; §3.12 row X annotated "basis superseded by A0.1d check; revisit in #9"; §8 item 4 note. No threshold accepted, no M-xxx upgraded, no D-xxx closed. |
| `pr-0.4` | 2026-12-01 | A0.6c (issue #20): extension in the separate file [`protocol-pr-0.4.md`](protocol-pr-0.4.md) (draft, `APEX-PROPOSAL`, PO approval by name required before any run). `pr-0.3` content above unchanged. |
| `pr-0.5` | 2026-12-01 | A0.6f (issue #23): extension in the separate file [`protocol-pr-0.5.md`](protocol-pr-0.5.md) (draft, `APEX-PROPOSAL`, PO approval by name required before any run). `pr-0.3` content above and `pr-0.4` unchanged. |
| `pr-0.6` | 2026-12-01 | A0.6g (issue #25): extension in the separate file [`protocol-pr-0.6.md`](protocol-pr-0.6.md) (draft, `APEX-PROPOSAL`, PO approval by name required before any run). `pr-0.3` content above, `pr-0.4` and `pr-0.5` unchanged. |
