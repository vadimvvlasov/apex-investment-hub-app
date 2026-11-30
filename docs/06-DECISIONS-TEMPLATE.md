# Apex V2 — Methodology & Architecture Decisions

**Canonical decision journal** (the `DECISIONS.md` referenced in `00-MASTER-SPEC.md`).
IDs D-001…D-016 match the summary table in `00-MASTER-SPEC.md` §17; this file is the source of truth.

Использовать этот журнал для закрытия всех AMBIGUOUS / SOURCE-PARTIAL вопросов. Не удалять старые записи: supersede новой записью. Новые решения получают следующий свободный ID (D-017+), номера не переиспользуются.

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

### D-016 — Deployment and user model
- Status: OPEN
- Current position: multi-user cloud not assumed for MVP.
- Exact decision: single-user local-first or authenticated hosted product; local/cloud.

## ID history

Before 2026-11-30 this file used a different D-001…D-012 numbering. Mapping old → current:
D-006 entry order → **D-007**; D-007 stop model → **D-008** (+ D-009); D-008 risk budget → **D-010 + D-011**;
D-009 exit hierarchy → **D-009**; D-010 market regime → **D-012**; D-011 short → **D-013**;
D-012 provider & deployment → **D-015 + D-016**. D-001…D-005 unchanged. D-006 and D-014 are new here.
