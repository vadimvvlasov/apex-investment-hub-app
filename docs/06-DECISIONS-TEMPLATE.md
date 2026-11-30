# Apex V2 — Methodology & Architecture Decisions

Использовать этот журнал для закрытия всех AMBIGUOUS / SOURCE-PARTIAL вопросов. Не удалять старые записи: supersede новой записью.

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
- Exact decision: минимальная доходность/длительность/качество тренда и допустимый drawdown.

### D-002 — Phase 2 base requirements
- Status: OPEN
- Exact decision: минимальная продолжительность, ширина базы, число касаний, способ измерять боковой диапазон.

### D-003 — Phase 3 breakout confirmation
- Status: OPEN
- Exact decision: monthly close, buffer, число закрытий, volume, retest, invalidation.

### D-004 — Phase 4 confirmation
- Status: OPEN
- Exact decision: какой именно бар/событие окончательно подтверждает Phase 4 и как оно связано с Bull Flag.

### D-005 — Bull Flag criteria
- Status: OPEN
- Exact decision: pole, retracement, flag duration, volume contraction, pivot, breakout trigger and invalidation.

### D-006 — Entry order semantics
- Status: OPEN
- Exact decision: trigger price, next bar/stop entry, gap handling, expiry/cancel policy.

### D-007 — Stop model
- Status: OPEN
- Exact decision: ATR period/timeframe/multiplier and whether Daily SMA50 / support can extend holding.

### D-008 — Risk budget
- Status: OPEN
- Exact decision: per-leg, per-campaign, per-name, sector and total portfolio limits; add-on risk treatment.

### D-009 — Exit hierarchy
- Status: OPEN
- Exact decision: precedence between ATR stop, Daily SMA50 breach, support level and manual exit.

### D-010 — Market regime restriction
- Status: OPEN
- Exact decision: policy for neutral/sideways and bear market; distinct from stock-specific 4PS phase.

### D-011 — Short profile
- Status: OPEN
- Exact decision: scope, mirrored rules, borrow/locate requirements and independent validation.

### D-012 — Data provider and deployment
- Status: OPEN
- Exact decision: market coverage, historical depth, real-time need, licensing budget, local/cloud and user count.
