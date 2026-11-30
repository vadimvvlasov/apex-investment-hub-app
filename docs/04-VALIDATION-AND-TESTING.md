# Apex V2 — Validation & Testing Specification

## 1. Testing pyramid

1. Unit tests for pure domain functions and calculations.
2. Golden fixture tests for phase transitions and methodology rules.
3. Contract tests for providers, repositories and APIs.
4. Integration tests for end-to-end workflows.
5. UI workflow tests for human review and risk confirmation.
6. Backtest validation / walk-forward checks.
7. Paper trading monitoring before any live-intent release.

## 2. Mandatory test groups

### Data
- No SMA50 before 50 valid bars; no SMA200 before 200 valid bars.
- Missing bar and stale bar produce unknown status, never pass.
- Split/dividend adjustment correctness.
- Duplicate, revised and out-of-order bars.
- Exchange holiday and timezone boundaries.
- Vendor outage never silently falls back to mock.

### 4PS
- Phase 1 candidate with insufficient evidence remains manual review.
- Phase 2 consolidation bounds and duration evidence are stable.
- Phase 3 breakout creates watch event, not entry.
- Failed breakout returns to Phase 2 / review without deleting history.
- Phase 4 requires approved evidence and completed timeframe checklist.
- Phase 4 end creates a new cycle while preserving previous cycle.
- Manual override retains original system assessment and reason.

### Multi-timeframe / setup
- Weekly SMA50/SMA200 conditions evaluated on completed weekly bar.
- Daily SMA20/SMA50/SMA200 conditions evaluated on completed daily bar.
- Bull Flag accepted only when all required evidence fields are present and reviewer confirms (until full algorithm approved).
- Entry trigger uses the correct confirming breakout bar and cannot execute before its timestamp.

### Risk / campaign
- Long/short stop side validation.
- Zero/negative/NaN/infinite input rejection.
- Share rounding, currency and fees.
- Per-leg, campaign and portfolio risk caps.
- Add-on blocked for losing/closed campaign.
- Stop changes obey configured monotonicity rules.
- Partial and full exits preserve leg/campaign history.
- Stop gap/slippage does not imply guaranteed risk amount.

### Backtest
- No future bar access.
- No same-close fill where signal requires that close to be known after session.
- Point-in-time fundamentals.
- Delisted stock inclusion and historical universe membership.
- Cost and slippage assumptions documented and versioned.
- Identical data/config snapshot produces identical run output.

## 3. Golden fixture format

Each fixture contains:
- fixture id and purpose;
- instrument and timeframe;
- data snapshot (or stable file hash);
- data source / adjustment details;
- decision timestamp;
- expected state and evidence;
- expected blocked/allowed decisions;
- methodology version;
- human reviewer and rationale.

Synthetic fixtures may test logic but must be labelled synthetic. They must never be mistaken for real historical performance evidence.

## 4. Backtest methodology

Use event-based simulation. Strategy parameters are frozen by version. Define train, validation, out-of-sample and walk-forward windows before tuning. Report transaction costs, spreads, slippage and corporate action treatment. Report benchmark and exposure, not only raw return. Flag parameter instability and concentration of returns in a few names.

## 5. Release gates

- Gate 1: phase rules signed off.
- Gate 2: provider licensing and historical quality confirmed.
- Gate 3: indicator calculations verified against independent reference values.
- Gate 4: Phase state-machine fixtures pass.
- Gate 5: risk guardrails validated at service level.
- Gate 6: end-to-end Review → Risk Preview → Paper intent works.
- Gate 7: backtest is point-in-time and reproducible.
- Gate 8: paper mode has monitoring and no critical issues for an agreed observation window.

No release can bypass a gate by marking a requirement as visually complete.
