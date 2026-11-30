# Task template (groomed issue body)

PM fills this. An engineer who never talked to PM must be able to deliver from this issue
and the linked docs alone. Sections 1–4 required; section 5 required (write `none` where empty).

```md
## Goal
<1–2 sentences: what outcome exists after this task and why it matters.>

## Acceptance criteria
- [ ] <checkable from the result, not from the author's claims>
- [ ] <normal case>
- [ ] <boundary / missing / stale / invalid input case, if applicable>
- [ ] <error state is explicit and user-safe, if applicable>
- [ ] Build, lint, typecheck and tests pass (`type:code`) / deliverable files exist at stated paths (`type:research|decision`)

## Out of scope
- <item> → #<follow-up issue>   (never silently drop; create follow-up issue or write "not planned")

## Constraints
- Files/dirs allowed to change: <paths>
- Libraries / tools: <…>
- Guidelines to follow: <docs/... sections>
- Must not: <task-specific prohibitions, e.g. "no numeric Phase 1 threshold">

## Traceability
- Task ID / EPIC: <A0.1 / EPIC A>
- Type: research | decision | code
- Spec refs: <file §section, ...>
- Methodology refs: <M-xxx (status), D-xxx (status)> | none
- Dependencies: <Task IDs / #issues that must be closed> | none
- Data requirements: <inputs, source, timestamp, quality status> | none
- Required test groups (`04` §2): <Data / 4PS / Multi-timeframe / Risk / Backtest> | none
- Release gate impact (`04` §5): <Gate N> | none
```

## Rules for PM

- Each criterion maps to Definition of Ready (`00` §16): outcome, inputs/outputs/errors,
  methodology status, dependencies, testable criteria, data requirements.
- If a criterion depends on a D-xxx with status `OPEN` → do not invent a value; mark the issue
  `status:blocked` (or type `decision`) and name the decision.
- Prefer 3–8 criteria. More → split the task and link follow-ups.
