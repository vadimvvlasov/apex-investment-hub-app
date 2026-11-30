# Apex V2 — UX/UI Specification

## 1. Product navigation

- Overview
- Screener
- Candidate Workspace
- Portfolio
- Journal
- Backtest & Paper
- Data Health
- Settings

Persistent header shows workspace mode (`MOCK`, `RESEARCH`, `PAPER`, `LIVE DATA`), data provider status and last successful refresh. Mock cannot visually resemble Live.

## 2. Overview

Priority order:
1. Data health / stale provider warning.
2. Market regime and timeframe evidence.
3. Review queue: Phase 3 candidates awaiting confirmation; Phase 4 candidates needing setup review.
4. Risk alerts and campaign stop alerts.
5. Active campaigns and upcoming review tasks.

Avoid decorative metrics without a traceable source. No static funnel counts.

## 3. Screener

Required controls:
- Universe / asset class / exchange.
- Data quality and minimum liquidity.
- 4PS phase and cycle status.
- Market regime compatibility.
- RS period/rank and optional fundamental profile.
- Sector/industry and search.
- Sort direction explained in UI.

Each row/card includes ticker, last completed close, timestamp, source, phase, confidence/status, RS, optional quality flags, and next action. Unknown/stale items cannot appear in the same visual state as passed candidates.

## 4. Candidate Workspace

### Header
Instrument identity, current quote, source/time, mode, 4PS phase, market regime, data quality.

### Tabs / sections
- Monthly 4PS
- Weekly & Daily Confirmation
- Entry Setup
- Fundamentals & Relative Strength
- Risk Preview
- History & Notes

### Monthly 4PS chart
- Default timeframe Monthly.
- Clearly labelled phase bands (colours + text, not colour alone).
- Phase cycle timeline and transitions.
- Phase 2 base boundaries and duration.
- Phase 3 breakout annotation and failure/retest notes.
- Phase 4 start and return since confirmation.
- Evidence panel with rule status.

### Multi-timeframe checklist
Each condition displays current value, threshold, last completed bar, source, and `Pass/Fail/Unknown/Stale`. Link directly to relevant chart.

### Entry setup
Display Bull Flag annotations and manual checklist. Show `Not reviewed` until reviewer confirms required elements. Never auto-label a noisy pattern as confirmed.

### Decision summary
States:
- `NOT ELIGIBLE`
- `WATCH`
- `NEEDS REVIEW`
- `ENTRY SETUP READY`
- `BLOCKED BY RISK`
- `DATA UNAVAILABLE`

List all passed, failed and unknown rules, plus the single next action.

## 5. Risk Preview

Before creating trade intent display:
- planned trigger / assumed fill price;
- stop model and stop price;
- number of shares;
- notional exposure;
- dollar and percent risk;
- campaign risk after entry;
- total portfolio open risk after entry;
- sector/single-name concentration;
- estimated fees/slippage (where available);
- warnings for gaps and non-guaranteed stop fills.

Require explicit confirmation. No auto-submit after prefill.

## 6. Portfolio

Show campaigns first, then expandable legs. Campaign card includes total shares, weighted average entry, current value, realized/unrealized P&L, current stop model, campaign risk and timeline. Individual legs show entry, stop, risk-at-entry, current status and exit events.

Add-on flow is a preview and must show eligibility + total risk impact. Closing a leg requires reason selection or note. Deleting a position is not the same as closing it; keep immutable journal.

## 7. Journal

Filters by instrument, campaign, date, strategy version, phase, setup, entry/exit reason. Timeline includes phase decisions, manual overrides, intent approvals, paper fills, add-ons, stop changes and exits. Support CSV/JSON export with schema version and timezone.

## 8. Data Health

Provider cards: connection status, last success, last bar date by timeframe, history depth, missing sessions, revision alerts, rate limit/errors. Show affected instruments and disable affected signals when necessary.

## 9. Accessibility and responsiveness

- Keyboard-operable navigation, dialogs, tables and chart controls.
- Visible focus rings and accessible names.
- Contrast compliant; signals never colour-only.
- Desktop optimized for chart + evidence side-by-side.
- Tablet stacks analysis panels.
- Mobile shows key status first and charts full-width; table may become cards.
- Loading, empty, stale, error and insufficient-history states designed explicitly.
