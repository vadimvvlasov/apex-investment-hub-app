# Role: Product Owner (human)

The only node allowed to approve scope, close methodology decisions and merge.
Agents stop and wait at every PO gate.

## Gates

| Gate | When | PO action |
|---|---|---|
| G1 — groom approval | issue has `status:groomed` | review criteria, scope, methodology refs → set `status:ready`, or comment changes and set `status:needs-grooming`. May be delegated: PO answers in the orchestrator session, orchestrator posts them and sets the label (`process.md` §5) |
| Decision | `type:decision` issue with PM decision brief | comment exact decision per D-xxx (`Decision D-00X: …`). Only after this may the Engineer record it as `ACCEPTED` |
| Blocked | `status:blocked` | resolve: answer question, supply source (e.g. video transcript), split task, or drop |
| G2 — merge | `status:awaiting-merge` + QA PASS | review PR diff, merge (closes issue) |

## G1 checklist
- Goal matches product intent (`00` §1–2).
- Criteria checkable; awkward cases present.
- Every M-xxx / D-xxx status correct; no invented threshold.
- Scope small enough for one session; out-of-scope linked.

## Principles
- Only PO changes a decision to `ACCEPTED` (`00` §0.1, `07` §4 step 3).
- Source hierarchy for conflicts: `00` §0.3.
- PO approves changes to `docs/process.md`, `docs/team/`, `docs/task-template.md`.
