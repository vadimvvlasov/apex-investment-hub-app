# Apex V2 — Methodology & Architecture Decisions

**Canonical decision journal** (the `DECISIONS.md` referenced in `00-MASTER-SPEC.md`).
IDs D-001…D-018 match the summary table in `00-MASTER-SPEC.md` §17; this file is the source of truth.

Использовать этот журнал для закрытия всех AMBIGUOUS / SOURCE-PARTIAL вопросов. Не удалять старые записи: supersede новой записью. Новые решения получают следующий свободный ID (D-018+), номера не переиспользуются.

## Decision template

```md
### D-XXX — <короткое название>
- Status: OPEN | ACCEPTED | REJECTED | SUPERSEDED
- Owner:
- Date:
- Applies from Strategy Profile version:
- Source references:
- Exact decision:
- Rationale:
- Alternatives considered:
- Impact on domain model/API/UI:
- Required golden fixtures:
```

## Initial open decisions

### D-001 — Phase 1 measurable definition
- Status: SUPERSEDED by D-001 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: assisted/manual in first release.
- Exact decision: минимальная доходность/длительность/качество тренда и допустимый drawdown.

### D-002 — Phase 2 base requirements
- Status: SUPERSEDED by D-002 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: configurable; not hardcoded.
- Exact decision: минимальная продолжительность, ширина базы, число касаний, способ измерять боковой диапазон.

### D-003 — Phase 3 breakout confirmation
- Status: SUPERSEDED by D-003 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: Phase 3 watch only.
- Exact decision: monthly close, buffer, число закрытий, volume, retest, invalidation.

### D-004 — Phase 4 confirmation
- Status: SUPERSEDED by D-004 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: separate from initial breakout.
- Exact decision: какой именно бар/событие окончательно подтверждает Phase 4 и как оно связано с Bull Flag.

### D-005 — Bull Flag criteria
- Status: SUPERSEDED by D-005 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: assisted review in MVP.
- Exact decision: pole, retracement, flag duration, volume contraction, pivot, breakout trigger and invalidation.

### D-006 — Moving average data basis
- Status: SUPERSEDED by D-006 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: completed bars only.
- Exact decision: SMA/ATR считаются по adjusted или unadjusted close; политика для corporate actions.

### D-007 — Entry trigger and order semantics
- Status: SUPERSEDED by D-007 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: above high of Phase-4-confirming breakout bar.
- Exact decision: trigger price, stop order / next bar / close entry, gap handling, expiry/cancel policy.

### D-008 — Initial stop model
- Status: SUPERSEDED by D-008 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: ATR model supported by source.
- Exact decision: ATR period, timeframe, multiplier, reference price; trailing cadence.

### D-009 — Trend exit hierarchy
- Status: SUPERSEDED by D-009 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: ATR, Daily SMA50, support are distinct options.
- Exact decision: primary model and precedence between ATR stop, Daily SMA50 breach, support level and manual exit.

### D-010 — Add-on sizing
- Status: SUPERSEDED by D-010 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: separate leg, risk budgeted.
- Exact decision: risk per add-on leg, per-campaign cap, condition for add-on (e.g. previous stop at break-even).

### D-011 — Portfolio / day risk caps
- Status: SUPERSEDED by D-011 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: stored separately, no merged magic number.
- Exact decision: risk-per-leg, per-campaign, per-name, sector, total portfolio heat and daily caps.

### D-012 — Market regime restriction
- Status: SUPERSEDED by D-012 (v2) in "Spec v2 decisions (A0.9, 2026-12-09)" below; this text is kept as history
- Current position: independent of stock-specific 4PS phase.
- Exact decision: policy for neutral/sideways and bear market (hard no-entry or warning).

### D-013 — Short profile
- Status: OPEN (PO decision A recorded in D-013 (v2) below; stays OPEN, deferred)
- Current position: separate optional extension, disabled by default.
- Exact decision: scope, mirrored rules, borrow/locate requirements and independent validation.

### D-014 — Fundamental filters
- Status: OPEN (PO decision A recorded in D-014 (v2) below; stays OPEN, deferred)
- Current position: optional profiles, not part of the 4PS definition.
- Exact decision: which fundamental rules are mandatory for the Apex universe.

### D-015 — Market data vendor
- Status: OPEN
- Current position: abstracted provider interface.
- Exact decision: market coverage, historical depth, real-time need, licensing terms, budget.
- Research (non-product) data source is decided separately in D-017.

### D-016 — Deployment and user model
- Status: OPEN
- Current position: multi-user cloud not assumed for MVP.
- Exact decision: single-user local-first or authenticated hosted product; local/cloud.

### D-017 — Research data source & environment
- Status: ACCEPTED
- Owner: Product Owner
- Date: 2026-11-30
- Applies from Strategy Profile version: n/a — research-only environment; not part of any Strategy Profile.
- Source references: PO answers at G1 of #5, Q1 — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/5#issuecomment-7274513366 (2026-11-30); `docs/parameter-research/protocol.md` §7 (Data and sandbox options brief, Option A); `02-ARCHITECTURE-AND-DATA.md` §4 (Data contracts).
- Exact decision: Use a local `research/` sandbox (uv + yfinance or similar free data); do not wait for EPIC C/D/J (J9.x is at the end of the backlog). No single vendor is fixed ("or similar"). This decision is separate from D-015: D-015 stays about the production vendor (licensing, real-time, budget). Mandatory caveats (PO answer Q1):
  - (a) Survivorship bias: free data has no delisted names → survivorship bias; results are labelled "optimistic, survivorship-biased"; judge parameter robustness, not absolute returns.
  - (b) Licensing: personal research only, never shown as product data.
  - (c) Sandbox code is throwaway, never imported into `domain/` or production code.
  - (d) All data is labelled research-only (`02` §4 provenance fields; `RESEARCH` mode, `00` §13.1).
- Rationale (PO answer Q1; `protocol.md` §7): research does not wait for EPIC C/D/J, because J9.x is at the end of the backlog; D-015 is kept separate because it is about the production vendor (licensing, real-time, budget).
- Alternatives considered: `protocol.md` §7 Option B — local sandbox + paid survivorship-free research dataset (vendor TBD); Option C — wait for EPIC C/D/J (production data, SMA/ATR engines, replay).
- Impact on domain model/API/UI: none. Research data and code never enter the product (no import from `research/`, never shown as product data); no mock fallback.
- Required golden fixtures: none (no product rule changes).

### D-018 — Survivorship-free research dataset
- Status: ACCEPTED
- Owner: Product Owner
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research-only environment; not part of any Strategy Profile.
- Source references: PO decision comment on #16 — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/16#issuecomment-7546424132 (vadimvvlasov, 2026-12-09); `docs/parameter-research/option-b/README.md` §6 (decision brief and option definitions); `docs/parameter-research/protocol.md` §7 (Option B); D-017 in this file.
- Exact decision (PO comment, recorded verbatim): "PO decision D-018: option (c), C1, free sources only. A0.6l starts with a coverage probe (yfinance on delisted tickers + per-date coverage report), reported to PO before any snapshot build or re-run. C1 vs C2 and coverage bar decided by PO after the report. Fallback: (a). (b) remains a later Gate 7 check, not pursued now."
  - Option (c) is a free survivorship-reduced dataset, combination C1 (S&P 500 + S&P 400 membership); C2 is S&P 500 only (definitions: `option-b/README.md` §6).
  - Label for the new data: "survivorship-reduced, not survivorship-free"; research-only.
  - Not decided yet (PO, after the coverage report): (1) C1 vs C2; (2) the coverage bar. D-018 sets no coverage threshold, run budget or universe threshold.
  - Relation to other decisions: D-018 sits beside D-017, reuses its free-data sandbox and caveats (b)-(d), and neither amends nor supersedes it; D-017 stays ACCEPTED and unchanged. Caveat (a) of D-017 (survivorship bias) still applies to U0. D-015 is unaffected (none of these sources is suitable for product use) and stays OPEN.
- Rationale: PO decision on #16; the option comparison is in `option-b/README.md` §6. No rationale beyond the PO comment is added here.
- Alternatives considered: (a) stay on Option A / U0 — PO disposition: fallback. (b) wait for the D-015 production vendor or protocol §7 Option C — PO disposition: remains a later Gate 7 check, not pursued now.
- Impact on domain model/API/UI: none. Research data and code never enter the product (no import from `research/`, never shown as product data); no mock fallback.
- Required golden fixtures: none.

## Spec v2 decisions (A0.9, 2026-12-09)

Records the PO decisions on D-001…D-014 (PO comment on #37, posted by the orchestrator on explicit PO instruction). Each entry below supersedes the matching entry in "Initial open decisions" above (old text kept). **Scope of ACCEPTED (G1 answer 1): baseline for research protocol pr-0.8 only; not a product default and not a Strategy Profile value.** Spec v2 (SRC-30) is the source of the baseline values; R0 tie-break is not applied anywhere by these decisions (G1 answer 5). Statuses of D-013 and D-014 stay OPEN (deferred) as the PO decisions say.

### D-001 (v2) — Phase 1 measurable definition
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554454862; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-001: A. `p1_move` / `p1_dur` not decided (variants only)."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R25 as written (5-year window, max drawdown from peak <= 35%, 5-year growth > 0, ranking by R² of log(Close) regression, positive slope) + R24 monthly condition (Close > max(High) of the prior calendar year). Variants (spec grid, not baseline): `history_window = 5y / 10y`, `max_dd_filter = 35% / 30% / 50%`, `rank_metric = r2_log / max_dd / sma_respect`.
  - Not decided: `p1_move` and `p1_dur` (REFERENCE `p1_move=50`, `p1_dur=12`; no spec v2 counterpart): variants only, no baseline value. No minimum-return size and no minimum-duration number are set.
  - Conflicts: C4 (method level) and the Phase 1 part of the monthly view: recorded here as the PO baseline for research pr-0.8; M-001…M-005 text unchanged (see `01` §2 note).
  - Supersedes: the D-001 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) R25 as filter only, ranking unaccepted. (C) Keep Phase 1 assisted/manual; R25 research parameter only.
- Impact on domain model/API/UI: Data: 5y (variant 10y) daily history. Domain: Phase 1 computable in the research baseline; `p1_move`/`p1_dur` not baseline. UI: none now (research only). Risk: DD 35% is the spec's own formalization. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Price series with DD exactly 35% / just over; flat 5y growth; <5y history; R² of perfect vs noisy trend.

### D-002 (v2) — Phase 2 base requirements
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554454862; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-002: A. Width and touches not decided."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R8 as written: `consolidation_days` = trading days from previous ATH to breakout >= 126 (`min_consolidation_days = 126 / 63 / 252`, variants only for 63 / 252); shorter only via Type 2 (R28); used in ranking (R26).
  - Not decided: Base width (REFERENCE `base_width=35` %), number of touches, and range-measurement rule: not decided and not used in the baseline. REFERENCE `base_n=6` months is not the spec v2 baseline.
  - Conflicts: C4 (daily ATH-to-breakout days instead of monthly base range/width): baseline = spec v2 daily rule for research pr-0.8.
  - Supersedes: the D-002 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) R8 as a minimum plus a configurable, not defaulted, width criterion for assisted review. (C) Keep D-002 fully OPEN.
- Impact on domain model/API/UI: Data: full daily history to find the previous ATH. Domain: base length measured from previous ATH, not from a base range. Risk: 126 is the spec's own threshold. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Consolidation of exactly 125 / 126 trading days; no previous ATH (new listing); ATH made today.

### D-003 (v2) — Phase 3 breakout confirmation
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554454862; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-003: A. Volume is not part of breakout confirmation."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R4 (absolute ATH: Close > max(High) over all history; local resistance under an older ATH does not count) + R9 (breakout candle CLV = (Close - Low)/(High - Low) >= 0.75; `min_CLV = 0.75 / 0.6 / 0.9`) + R27 Type 1 retest within 60 days (`retest_window = 60 / 40 / 120`) with Low <= old_ATH + 1 x ATR(15); invalidation Close < old_ATH - 1 x ATR(15). Grid values other than the first are variants only.
  - Not decided: None beyond the PO line. Volume rule: explicitly not part of confirmation. REFERENCE `closes=1`, `sig_count=1`, `invalid="base_high"` are not spec baseline.
  - Conflicts: C4 and C6 (REFERENCE `ath=False`): baseline = spec v2 absolute-ATH rule for research pr-0.8; REFERENCE code change is out of scope here (#39). M-004 text unchanged.
  - Supersedes: the D-003 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) As (A) with CLV and retest grid values as variants only, no CLV baseline. (C) Keep monthly close confirmation (M-004 form); spec v2 daily rules only as research variants.
- Impact on domain model/API/UI: Data: daily OHLC, ATR(15). Domain: ATH-break state + retest state machine. Risk: invalidation uses a 1 x ATR buffer (spec's number). Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): CLV exactly 0.75 / 0.7499; local high below older ATH (not counted); retest on day 60 / 61; close just below old_ATH - 1 ATR.

### D-004 (v2) — Phase 4 confirmation
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554454862; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-004: A."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = Phase 4 confirmed by the R27 breakout signal after the retest (Signal_t <=> Close_t > max(High_{t-20..t-1})); entry only after it (consistent with `tasks.md`: no entry intent on Phase 3 without confirmed Phase 4); `entry_signal` variants (`retest_touch / pullback_hold / nth_signal(2,3)`) stay in the grid.
  - Not decided: None beyond the PO line.
  - Conflicts: C4: spec v2 has no explicit "Phase 4" term; "retest + breakout signal" plays that role (mapping C4), as accepted by the PO for the research baseline.
  - Supersedes: the D-004 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) Phase 4 = first buy-stop fill (R11), not the signal. (C) Keep D-004 OPEN; R27 only as research entry.
- Impact on domain model/API/UI: Domain: Phase 4 state defined by a signal event. Risk: none beyond D-007. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Breakout without retest; retest then signal; signal after invalidation.

### D-005 (v2) — Bull Flag criteria
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554454862; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-005: A. `pole_*` / `retr` / `flag_*` not decided."
  - Option A as defined in the PM brief: APEX-PROPOSAL = D-005 superseded for the research/baseline entry by the R28 Type 2 definition (price above ATH; after the last high a day with Low <= SMA20; all closes since that high > SMA50; then breakout signal + buy-stop; also used for adds, R20; `t2_pause = pullback_sma20 / time_10d / none`). Bull Flag geometry remains assisted review.
  - Not decided: Bull Flag geometry: pole, retracement, flag duration, volume (REFERENCE `pole_len`, `pole_gain`, `retr`, `flag_dur`, `flag_vol`): not decided.
  - Conflicts: C3 (M-010 vs R28): baseline entry pattern = Type 2 for research pr-0.8; M-010 text unchanged (see `01` §2 note).
  - Supersedes: the D-005 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) R28 as a second pattern next to Bull Flag; D-005 OPEN for geometry. (C) Keep D-005 OPEN, R28 research-only.
- Impact on domain model/API/UI: Domain: Type 2 pullback pattern (SMA20 touch, closes > SMA50). UI: none now. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Pullback with a close below SMA50; no SMA20 touch; repeated pullbacks.

### D-006 (v2) — Moving average data basis
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554455719; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-006: A."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R32: `price_adjustment = split_only` for ATH, breakouts, SMA, ATR, Donchian (like TradingView); dividends counted in returns separately; delisted stocks must be in the data; closed bars only. Variant: `split_div`.
  - Not decided: None beyond the PO line. How dividends are applied to the equity curve is not specified in the PO comment.
  - Conflicts: C9 (REFERENCE `mode="split+dividend"`): baseline = `split_only` for research pr-0.8; REFERENCE code change is out of scope here (#39).
  - Supersedes: the D-006 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) `split_div` baseline (current REFERENCE). (C) Unadjusted close (not in the spec grid).
- Impact on domain model/API/UI: Data: split factors and dividend series per name. Domain: one adjustment basis for SMA/ATR/ATH. Risk: results differ by basis. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): 2:1 split; reverse split; dividend-adjusted vs split-only ATH; split day creates no false ATH/breakout; stop not triggered by split gap.

### D-007 (v2) — Entry trigger and order semantics
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554455719; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-007: A. R12 (gap skip > 1×ATR) is in the baseline. Tick offset not decided."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R11 + R12 as written: buy-stop above High of the signal candle for the next session; gap above level = fill at Open (fill = max(Open, trigger)); valid 1 trading day then cancelled (`buy_stop_valid_days = 1 / 3 / 5`, `entry_execution = buy_stop_above_high / next_open / close`); R12: skip if Open_next > Close_signal + 1 x ATR(15) (`max_gap_atr = 1.0 / none / 0.5 / 2.0`; 1.0 = baseline per PO).
  - Not decided: Tick offset ("a few cents" above High): not decided; no number set.
  - Conflicts: C10 (REFERENCE `expiry=10` vs 1): baseline = 1 day for research pr-0.8; REFERENCE code change is out of scope here (#39).
  - Supersedes: the D-007 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) (A) without R12 (`max_gap_atr = none`). (C) `next_open` execution.
- Impact on domain model/API/UI: Data: daily OHLC next session. Domain: order object with trigger, expiry, fill rule. Risk: gap fills at Open can exceed planned risk. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Gap above trigger; no touch (cancel); Open exactly Close_signal + 1 ATR.

### D-008 (v2) — Initial stop model
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554455719; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-008: A. ATR smoothing method not decided. M-012 superseded for baseline (note only, text kept)."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R13 as written: Stop_0 = Entry - 4 x ATR(15); Stop_t = max(Stop_{t-1}, HighestClose - 4 x ATR(15)); daily ATR; never lowered. Variants: `stop_method = atr15x4 / donchian20 / max_of_both`; `atr_mult = 4 / 5 / 6`; `atr_period = 15 / 14 / 20`; `trail_anchor = highest_close / highest_high / close`; `donchian_period = 20 / 10 / 55`.
  - Not decided: ATR smoothing method (Wilder as in REFERENCE `atr_method="wilder"` vs simple): not decided.
  - Conflicts: C2 (M-012 vs R13): M-012 (ATR(5) x 2-4) superseded for baseline by D-008; note only, M-012 text and status unchanged (see `01` §2 note). C5 (REFERENCE `atr_period=7`): baseline = ATR(15); REFERENCE code change out of scope here (#39).
  - Supersedes: the D-008 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) (A) with M-012 range kept as research variants. (C) Donchian20 as baseline.
- Impact on domain model/API/UI: Data: daily ATR(15). Domain: monotone stop. Risk: stop distance 4 ATR drives position size (R14). Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Rising ATR after entry; stop tightening; highest close updates; stop never lowered; gap past stop fills at Open.

### D-009 (v2) — Trend exit hierarchy
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554455719; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-009: A. Support-level exit not decided."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = hybrid R18 + SMA50 R19 in parallel (earliest trigger wins). R18: while stop < average entry, first touch exit (Low <= Stop, fill min(Open, Stop)); when stop >= average entry, exit on close at the second stop break within 20 days (`exit_mode = hybrid / first_touch / second_break`, `second_break_window = 20 / 10 / 40`). R19: exit at next open if daily Close < SMA50 (`sma_exit = SMA50 / none / SMA20 / SMA50_weekly`). Manual exit always allowed.
  - Not decided: Support-level / structure exits: not decided, outside the baseline. R30 regime tightening is handled in #40, not here.
  - Conflicts: C11 (REFERENCE `trigger="close"`), C12 (REFERENCE `exit_model=1`; baseline = model 4): baseline = hybrid + SMA50 for research pr-0.8; REFERENCE code change out of scope here (#39). M-013 text unchanged.
  - Supersedes: the D-009 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) `first_touch` only + SMA50. (C) `second_break` only + SMA50.
- Impact on domain model/API/UI: Domain: exit hierarchy, fill rules per trigger. UI: none now. Risk: hybrid gives losses on first touch before protection. Average entry for multi-leg positions after adds follows the position's average. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Stop touch intraday while stop < avg entry; second break at day 20 / 21; Close < SMA50 with stop untouched; SMA50 close exit fills at next Open.

### D-010 (v2) — Add-on sizing
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554455719; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-010: A. Per-campaign cap not decided."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R20 + R21 + R22 as written: add on a Type 2 signal (R28) when Close - AvgEntry >= 1R and position is protected (`add_condition = profit_1R / in_profit / protected / atr_step`; baseline `profit_1R`); Shares_add = Equity x 1% / (Price_add - Stop_current), counted in R16 (`add_size = full_1pct / half_pyramid / 0.5pct`; baseline `full_1pct`); no adds when position value >= 25% of equity (`max_position_pct_for_adds = 25% / none / 15% / 35%`; baseline 25%). All entry filters apply (R2, R5, R6, R12, R16).
  - Not decided: Per-campaign cap (REFERENCE `camp_risk=2.0` is not from the spec): not decided.
  - Conflicts: C8 (REFERENCE `addon="none"`): baseline = add-ons per R20-R22 for research pr-0.8; REFERENCE code change out of scope here (#39).
  - Supersedes: the D-010 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) (A) with `protected` as the condition. (C) No add-ons in baseline (REFERENCE as is).
- Impact on domain model/API/UI: Domain: add legs share the position stop. Risk: adds can raise exposure; the spec's "1R implies protected" holds only if ATR does not grow after entry (mapping §5). Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): Profit 0.99R / 1.00R; add with ATR growth; position at 24.9% / 25%.

### D-011 (v2) — Portfolio / day risk caps
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554456405; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-011: A. Daily cap and per-campaign cap not decided. No sector cap (R34)."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R14 (`risk_per_trade = 1%`; variants 0.5% / 1.5% / 2%) + R15 (initial position <= 15% of equity) + R15a (sum of positions <= 100%, no leverage) + R16 (OpenRisk = sum(max(0, AvgEntry - Stop) x Shares)/Equity <= 20%; above it new entries blocked and signals wait in queue by R26; protected positions add no risk) + R34 (`sector_cap = none`). Shares = floor(min(0.01 x Equity/(Entry - Stop_0), 0.15 x Equity/Entry)).
  - Not decided: Daily risk cap and per-campaign risk cap (REFERENCE `daily_risk=4.0`, `camp_risk=2.0` are not from the spec): not decided. R26 queue ordering depends on proposal M-025 (#40).
  - Conflicts: No conflict resolution beyond the baseline; M-014 (0.5-2%, AMBIGUOUS) text and status unchanged; baseline 1% is the spec value.
  - Supersedes: the D-011 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) (A) with `risk_per_trade = 0.5%`. (C) Keep D-011 OPEN, caps stored separately without defaults.
- Impact on domain model/API/UI: Domain: Shares formula, OpenRisk service. Risk: central guardrail; leverage off is consistent with R15a. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): OpenRisk 19.99 / 20.00 / 20.01%; one protected position; 15% cap binds vs 1% risk binds.

### D-012 (v2) — Market regime restriction
- Status: ACCEPTED (research pr-0.8 baseline only)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554456405; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-012: A. R30 is decided in the M-027 follow-up (#40), not here."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = R2 hard no-entry in Neutral and Bear: Bull = Close(SPX) > SMA200 daily and > SMA200 weekly (closed bars); Bear = below both; Neutral = otherwise; new entries only in Bull (R1).
  - Not decided: R30 (regime tightening of trails, 4 x ATR(15) to 2 x ATR(15)): not decided here; decided in the M-027 follow-up #40.
  - Conflicts: C7 (REFERENCE `regime="none"`, `breadth_x=50`, `pyhl=False`): baseline = R2 gate for research pr-0.8; REFERENCE code change out of scope here (#39).
  - Supersedes: the D-012 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) Hard no-entry in Bear only; Neutral = warning. (C) No regime gate (REFERENCE `none`).
- Impact on domain model/API/UI: Data: SPX daily and weekly series (closed bars). Domain: regime state independent of stock phase. Risk: fewer entries. Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): SPX above daily but below weekly SMA200 (Neutral); incomplete weekly bar; exact equality.

### D-013 (v2) — Short profile
- Status: OPEN (deferred; baseline = option A)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554456405; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-013: A."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = Short excluded from baseline and research (R1 "Short excluded"). D-013 stays OPEN as a deferred optional extension, disabled by default.
  - Not decided: Scope of any future Short profile (mirrored rules, borrow/locate, independent validation): not decided, deferred.
  - Conflicts: None.
  - Supersedes: the D-013 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) REJECTED: no Short in the product. (C) Accept building mirrored rules now (needs separate research; not supported by spec v2).
- Impact on domain model/API/UI: None under (A): Short flag stays off by default (`tasks.md`). Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): None.

### D-014 (v2) — Fundamental filters
- Status: OPEN (deferred; baseline = option A)
- Owner: Product Owner (comment posted by the orchestrator on PO instruction)
- Date: 2026-12-09
- Applies from Strategy Profile version: n/a — research pr-0.8 baseline only; no Strategy Profile default is set.
- Source references: PO decision comment — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871 (2026-12-09); PM brief — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554456405; G1 answers — https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554506462; `docs/source-research/spec-v2-mapping.md` §1-§3; `docs/source-research/sources/po-strategy-spec-v2.md` (SRC-30).
- Exact decision (PO comment, recorded verbatim): "Decision D-014: A."
  - Option A as defined in the PM brief: APEX-PROPOSAL baseline = no mandatory fundamental rule; D-014 stays OPEN (optional profiles), to be revisited after #21 (A0.6j, point-in-time fundamentals).
  - Not decided: Which fundamental rules, if any, are mandatory for the Apex universe: not decided. Spec v2 contains no fundamental screen; no value is set.
  - Conflicts: None.
  - Supersedes: the D-014 entry in "Initial open decisions" (text kept).
- Rationale: PO instruction to accept option A (open sub-points stay not decided). No rationale beyond the PO comment is added here.
- Alternatives considered (PM brief): (B) REJECTED: no fundamental filters in the Apex universe. (C) Mandatory fundamental rule(s); PO must supply the rule text.
- Impact on domain model/API/UI: None under (A). Research-only; no product default.
- Required golden fixtures (built in A0.11, #39): None.

## ID history

Before 2026-11-30 this file used a different D-001…D-012 numbering. Mapping old → current:
D-006 entry order → **D-007**; D-007 stop model → **D-008** (+ D-009); D-008 risk budget → **D-010 + D-011**;
D-009 exit hierarchy → **D-009**; D-010 market regime → **D-012**; D-011 short → **D-013**;
D-012 provider & deployment → **D-015 + D-016**. D-001…D-005 unchanged. D-006 and D-014 are new here.
