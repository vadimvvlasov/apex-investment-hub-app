# Apex V2 — Development Process

**Status:** v1.1. Replaces the manual flow of `07-CLAUDE-CODE-PLAYBOOK.md` §4–6.

The main session is the **orchestrator**: it routes work between role subagents and PO gates.
It never grooms, implements, verifies, merges or closes an issue itself.

## 1. Basics

- Tasks are GitHub issues in `vadimvvlasov/apex-investment-hub-app`, one at a time.
  Created from a Task ID in `05-IMPLEMENTATION-BACKLOG.md` only on pickup; no mass import.
  Title `<TASK-ID> — <title>`; groomed body follows `docs/task-template.md`.
- One task = one clean session = one branch `feature/<task-id>-<slug>` = one PR `Closes #N`.
- Shared state lives in issue/PR comments, not in session context.
- Shared conventions every agent follows and QA enforces: `docs/tasks.md`.
- Session start: `Read docs/process.md and act as orchestrator for task <TASK-ID> (issue #N if it exists).`
  Resuming the same task after a gate may reuse the session; re-read issue and PR comments first.

## 2. Roles

| Role | Who | Instructions | Model / effort |
|---|---|---|---|
| Product Owner | human | `docs/team/product-owner.md` | — |
| PM | subagent `pm` | `docs/team/pm.md` | sonnet / medium |
| Software Engineer | subagent `software-engineer` | `docs/team/software-engineer.md` | sonnet / medium; opus for subtle methodology or correctness risk |
| QA Engineer | subagent `qa-engineer` | `docs/team/qa-engineer.md` | sonnet / high; never below the engineer |

Subagent definitions: `.claude/agents/`. Every subagent prompt contains the issue number,
the branch name and nothing that biases the verdict (QA never gets the engineer's self-assessment as truth).

## 3. Task types

`type:research` (docs with sources), `type:decision` (records after PO choice), `type:code` (code + tests).
All go through the same lifecycle; QA verifies docs-only tasks too.

## 4. Lifecycle

1. Pick the next Task ID whose dependencies are closed (order `07` §7). Create the issue with
   `status:needs-grooming`, `epic:<X>`, `type:<…>`.
2. **PM** grooms → `status:groomed` (or `status:blocked` with reason).
3. **G1 (PO):** stop until the issue has `status:ready`.
4. `type:decision`: stop until the PO decision comment exists.
5. **Engineer** delivers → PR `Closes #N`, report comment, `status:qa`.
6. **QA**, always a fresh subagent → verdict on PR and issue.
7. FAIL → `status:qa-failed`; continue the **same** engineer with `SendMessage`, QA comment as input,
   then a fresh QA. After 3 FAILs → `status:blocked`, escalate to PO.
8. PASS / PASS WITH NOTES → `status:awaiting-merge`. **G2 (PO):** PO merges; merge closes the issue.
9. Session ends. The next task starts in a new clean session.

`/goal` stop conditions: `groom task <ID>` → `status:groomed|blocked`;
`deliver task <ID> to merge gate` → `status:awaiting-merge|blocked`. A goal never spans two tasks; gates end the loop.

## 5. Rules

- Never move past G1/G2 without explicit PO action (label or comment by the human).
  Delegated G1: when the PO answers the G1 questions in the orchestrator session, the orchestrator
  posts the answers on the issue (marked "posted by orchestrator on PO instruction"), sets `status:ready`
  and closes issues the PO declares superseded. G2 (merge) and `Decision D-00X` comments stay with the PO.
- Never skip grooming or QA.
- Engineer never closes issues; QA never edits files; nobody pushes to `main`.
- Spec conflict or unapproved trading assumption → comment on the issue, `status:blocked`, stop. Never guess methodology.
- EPIC finished → EPIC review (`07` Prompt 7) by QA before the next EPIC.
- A session that corrects a spec updates it in the same PR. Changes to this file, `docs/team/`,
  `docs/tasks.md`, `docs/task-template.md` go through PO.

## 6. Labels

- status (exactly one): `status:needs-grooming`, `status:groomed`, `status:ready`, `status:in-progress`,
  `status:qa`, `status:qa-failed`, `status:awaiting-merge`, `status:blocked`. The agent finishing a step swaps it.
- type: `type:research`, `type:decision`, `type:code`. epic: `epic:A` … `epic:K`.
- `methodology`: touches M-xxx / D-xxx; PO checks rule statuses at G1.

## 7. References

Statuses and source hierarchy `00` §0.1/§0.3 · DoR/DoD `00` §16 · verifier checklist `05` (end) ·
tests and golden fixtures `04` · rule registry `01` §2 · decisions `06` · forbidden actions `07` §8.
