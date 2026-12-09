# Apex V2 — Methodology Rulebook (Implementation Companion)

**Status:** Draft / sign-off required. See `00-MASTER-SPEC.md` §3, §9 and §17.

## 1. Immutable concepts

- 4PS is a monthly cycle: Phase 1 Proven Performance → Phase 2 Consolidation Base → Phase 3 Breakout → Phase 4 Confirmed Trend.
- The first breakout is not automatically an entry.
- The sequence repeats after a Phase 4 trend ends and a new sideways base develops.
- Monthly 4PS classification precedes Weekly/Daily confirmation and tactical setup analysis.
- A bull flag is modelled as `EntrySetup`, not as a replacement for the monthly phase state machine.

## 2. Rule registry

| ID | Rule | Status | V2 implementation |
|---|---|---|---|
| M-001 | Classify 4 phases on Monthly | SOURCE-CONFIRMED | PhaseCycle + PhaseAssessment |
| M-002 | Phase 1 represents prior proven trending performance | SOURCE-CONFIRMED | Evidence + human approval until thresholds approved |
| M-003 | Phase 2 is sideways consolidation/base | SOURCE-CONFIRMED | Range, duration, high/low, annotations |
| M-004 | Phase 3 is breakout from Phase 2 base | SOURCE-CONFIRMED | Breakout event; pending confirmation |
| M-005 | Phase 4 is confirmed new trend | SOURCE-CONFIRMED | Confirmed state with evidence |
| M-006 | Do not enter on an unconfirmed Phase 3 breakout | SOURCE-CONFIRMED | Block trade intent |
| M-007 | Weekly close is above SMA50 and SMA200 (bull profile) | SOURCE-CONFIRMED | Completed weekly bar checklist |
| M-008 | Daily close is above SMA20, SMA50 and SMA200 (bull profile) | SOURCE-CONFIRMED | Completed daily bar checklist |
| M-009 | Entry above high of bar confirming Phase 4 | SOURCE-CONFIRMED | Configurable trigger execution model |
| M-010 | Bull Flag provides tactical entry pattern | SOURCE-CONFIRMED / PARTIAL | Assisted review pending exact geometry |
| M-011 | ATR used for initial/trailing stop | SOURCE-CONFIRMED | Versioned StopModel |
| M-012 | ATR(5) × 2–4 examples | SOURCE-PARTIAL | Preset candidate; confirm before Live profile |
| M-013 | Daily SMA50 breach used as exit in published checklist | SOURCE-CONFIRMED | Alternative ExitModel |
| M-014 | Risk allocation 0.5–2% per position; other aggregate ranges described | SOURCE-CONFIRMED / AMBIGUOUS | Separate risk budget fields; no merged magic number |
| M-015 | Compound by adding a new risk-sized leg to winner | SOURCE-CONFIRMED | Campaign legs, gated add-on preview |
| M-016 | Reverse rules for bear trend | SOURCE-PARTIAL | Separate short mirror profile, disabled by default |

**Spec v2 baseline notes (A0.9; PO decisions on #37, https://github.com/vadimvvlasov/apex-investment-hub-app/issues/37#issuecomment-7554616871).** Rule text and statuses above are unchanged. For the research pr-0.8 baseline only (not a product default), see `06-DECISIONS-TEMPLATE.md` "Spec v2 decisions":
- M-012 (ATR(5) × 2–4): superseded for baseline by D-008 (R13: ATR(15) × 4).
- M-008 (daily close above SMA20, SMA50, SMA200): superseded for baseline by spec v2 R24 (daily: Close > SMA50 and SMA200; conflict C1, `docs/source-research/spec-v2-mapping.md` §2), per PO G1 answer 3 and the PO clarification on #37; text and status kept.
- M-010 (Bull Flag): entry pattern for the baseline is the R28 Type 2 definition per D-005; Bull Flag geometry stays not decided.
- M-001…M-005 (monthly 4PS phases): phase and entry rules for the baseline follow D-001…D-004 (spec v2 daily rules, C4); M-001…M-005 text kept.

## 3. Phase assessment payload

```ts
export type Phase = 1 | 2 | 3 | 4;
export type AssessmentStatus =
  | "candidate"
  | "accepted"
  | "rejected"
  | "insufficient_data"
  | "manual_review_required";

export interface EvidenceItem {
  ruleId: string;
  status: "pass" | "fail" | "unknown" | "manual";
  summary: string;
  value?: number | string | boolean;
  sourceBarIds: string[];
  observedAt: string;
}

export interface PhaseAssessment {
  id: string;
  cycleId: string;
  phase: Phase;
  status: AssessmentStatus;
  startBarTime: string;
  endBarTime?: string;
  baseHigh?: number;
  baseLow?: number;
  breakoutLevel?: number;
  confidence?: number; // UI prioritization only; never overrides failed MUST rule
  evidence: EvidenceItem[];
  unresolvedRuleIds: string[];
  methodologyVersion: string;
  strategyProfileVersion: string;
  actor: "system" | "user";
  reason?: string;
}
```

## 4. Decision semantics

- `pass`: rule evaluated with valid data and passed.
- `fail`: rule evaluated with valid data and failed.
- `unknown`: missing/stale/insufficient evidence; never treated as pass.
- `manual`: human reviewed and supplied rationale.
- `accepted`: all required rules passed or explicitly approved by authorized reviewer according to policy.
- Confidence cannot compensate for a failed mandatory criterion.

## 5. State transition policy

- Only adjacent forward transitions are automatic candidates.
- Phase 3 may fail and return to Phase 2; retain failed event history.
- Phase 4 exit does not erase the prior cycle; create next cycle.
- System-generated and user-overridden assessments coexist; never overwrite source result.
- Retroactive manual edits create a new assessment revision and audit event.

## 6. Specific unresolved parameters

Do not implement as fixed thresholds until signed off:

- Phase 1 minimum move, duration, smoothness and tolerated drawdown.
- Phase 2 minimum duration, range width and shape.
- Breakout close/buffer, number of closes, volume confirmation and retest rule.
- Phase 4 confirmation event and distinction from entry trigger.
- Bull Flag pole/flag geometry, retracement, duration, volume, pivot and expiry.
- Exact ATR period, timeframe, multiplier and trailing cadence.
- Hierarchy between ATR stop, SMA50 exit and support-based discretionary extension.
- Risk per leg vs max risk per campaign vs portfolio heat.

## 7. Strategy profile versioning

A Strategy Profile is immutable after activation. New edits create a new version. Historical assessments, intents, positions and backtest runs keep the profile version with which they were created.
