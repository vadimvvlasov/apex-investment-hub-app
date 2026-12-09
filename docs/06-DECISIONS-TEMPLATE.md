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
- Status: OPEN
- Current position: assisted/manual in first release.
- Exact decision: минимальная доходность/длительность/качество тренда и допустимый drawdown.

### D-002 — Phase 2 base requirements
- Status: OPEN
- Current position: configurable; not hardcoded.
- Exact decision: минимальная продолжительность, ширина базы, число касаний, способ измерять боковой диапазон.

### D-003 — Phase 3 breakout confirmation
- Status: OPEN
- Current position: Phase 3 watch only.
- Exact decision: monthly close, buffer, число закрытий, volume, retest, invalidation.

### D-004 — Phase 4 confirmation
- Status: OPEN
- Current position: separate from initial breakout.
- Exact decision: какой именно бар/событие окончательно подтверждает Phase 4 и как оно связано с Bull Flag.

### D-005 — Bull Flag criteria
- Status: OPEN
- Current position: assisted review in MVP.
- Exact decision: pole, retracement, flag duration, volume contraction, pivot, breakout trigger and invalidation.

### D-006 — Moving average data basis
- Status: OPEN
- Current position: completed bars only.
- Exact decision: SMA/ATR считаются по adjusted или unadjusted close; политика для corporate actions.

### D-007 — Entry trigger and order semantics
- Status: OPEN
- Current position: above high of Phase-4-confirming breakout bar.
- Exact decision: trigger price, stop order / next bar / close entry, gap handling, expiry/cancel policy.

### D-008 — Initial stop model
- Status: OPEN
- Current position: ATR model supported by source.
- Exact decision: ATR period, timeframe, multiplier, reference price; trailing cadence.

### D-009 — Trend exit hierarchy
- Status: OPEN
- Current position: ATR, Daily SMA50, support are distinct options.
- Exact decision: primary model and precedence between ATR stop, Daily SMA50 breach, support level and manual exit.

### D-010 — Add-on sizing
- Status: OPEN
- Current position: separate leg, risk budgeted.
- Exact decision: risk per add-on leg, per-campaign cap, condition for add-on (e.g. previous stop at break-even).

### D-011 — Portfolio / day risk caps
- Status: OPEN
- Current position: stored separately, no merged magic number.
- Exact decision: risk-per-leg, per-campaign, per-name, sector, total portfolio heat and daily caps.

### D-012 — Market regime restriction
- Status: OPEN
- Current position: independent of stock-specific 4PS phase.
- Exact decision: policy for neutral/sideways and bear market (hard no-entry or warning).

### D-013 — Short profile
- Status: OPEN
- Current position: separate optional extension, disabled by default.
- Exact decision: scope, mirrored rules, borrow/locate requirements and independent validation.

### D-014 — Fundamental filters
- Status: OPEN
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

## ID history

Before 2026-11-30 this file used a different D-001…D-012 numbering. Mapping old → current:
D-006 entry order → **D-007**; D-007 stop model → **D-008** (+ D-009); D-008 risk budget → **D-010 + D-011**;
D-009 exit hierarchy → **D-009**; D-010 market regime → **D-012**; D-011 short → **D-013**;
D-012 provider & deployment → **D-015 + D-016**. D-001…D-005 unchanged. D-006 and D-014 are new here.
