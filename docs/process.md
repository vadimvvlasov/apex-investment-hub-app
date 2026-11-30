# Apex V2 — Development Process (Graph Engineering)

**Status:** v1.0. Applies to all work from EPIC A onwards.
Replaces the manual flow of `07-CLAUDE-CODE-PLAYBOOK.md` §4–6.

Development is a graph of specialized agents. The main session is the **orchestrator**.
Agents are **nodes**; handoffs through GitHub issues/PRs are **edges**; Product Owner
approvals are **gates**.

## 1. Basic rules

- Tasks are GitHub issues in `vadimvvlasov/apex-investment-hub-app`. One task at a time.
- Source backlog: `05-IMPLEMENTATION-BACKLOG.md`. An issue is created from a Task ID
  (`A0.1`, `B1.3`, …) only when it is picked up for grooming. Do not mass-import.
- Issue title: `<TASK-ID> — <title>`, e.g. `A0.1 — Extract source rules`.
- Groomed issue body follows `docs/task-template.md`.
- Read acceptance criteria before starting and before finishing.
- One task = one branch `feature/<task-id>-<slug>` (e.g. `feature/a0.1-source-rules`) = one PR with `Closes #N`.
- Commit regularly, conventional commits: `type(scope): description`.
- Issue/PR comments are the shared state between agents. Every agent starts fresh and reads them.
- Specs live in `docs/` (the playbook mentions `docs/spec/` — read it as `docs/`).
- V1 Lovable draft `../apex-investment-hub/` is a **read-only reference** (`00-MASTER-SPEC.md` §14).
  Never copy its mock data or hardcoded thresholds as canonical.

## 2. Roles

| Role | Kind | File | One-line duty |
|---|---|---|---|
| Product Owner | human | `docs/team/product-owner.md` | approves groomed tasks, closes D-XXX decisions, merges PRs |
| PM | agent | `docs/team/pm.md` | grooms issue into template, guards methodology status |
| Software Engineer | agent | `docs/team/software-engineer.md` | implements one groomed task, opens PR |
| QA Engineer | agent | `docs/team/qa-engineer.md` | verifies against criteria, posts PASS/FAIL, never fixes |
| Orchestrator | main session | this file | routes work between nodes, does not groom/implement/test |

## 3. Graph

```text
              ┌──────────── type:decision only ────────────┐
              │                                            v
[pick Task] → PM groom → (G1) PO approve → [PO decision D-XXX] → Engineer → QA ──PASS──→ (G2) PO merge → done
                 ^            │ reject                          ^          │
                 └────────────┘                                 └── FAIL ──┘  (max 3 loops, then → PO)
```

- **G1 — groom gate (human):** PO reviews the groomed issue and sets `status:ready`.
  No code or doc deliverable starts before G1.
- **Decision node (human, `type:decision` only):** PM attaches a decision brief
  (options, sources, impact); PO writes the decision as an issue comment.
  Only then Engineer records it in `06-DECISIONS-TEMPLATE.md` / `01-METHODOLOGY-RULEBOOK.md`.
- **G2 — merge gate (human):** PO merges the PR after QA PASS. Merge closes the issue.

## 4. Task types

| Label | Deliverable | Example |
|---|---|---|
| `type:research` | docs with sources, no code | A0.1 |
| `type:decision` | decision records after PO choice | A0.2–A0.5 |
| `type:code` | code + tests | B1.1+ |

All types go through the same graph. Engineer produces the deliverable; QA verifies it.

## 5. Lifecycle (orchestrator algorithm)

1. Pick next Task ID from `05-IMPLEMENTATION-BACKLOG.md` whose dependencies are closed
   (order: `07-CLAUDE-CODE-PLAYBOOK.md` §7). Create issue: labels `status:needs-grooming`, `epic:<X>`, `type:<…>`.
2. Launch **PM** subagent → groomed issue, label `status:groomed` (or `status:blocked` with reason).
3. **Stop and wait for G1.** Proceed only when issue has `status:ready`.
4. `type:decision`: wait for PO decision comment.
5. Launch **Engineer** subagent → branch, commits, PR `Closes #N`, comment on issue, label `status:qa`.
6. Launch **QA** subagent in a fresh context → verdict comment on PR and issue.
7. FAIL → label `status:qa-failed`, back to step 5 with QA comment as input.
   After 3 FAILs on same task → `status:blocked`, escalate to PO.
8. PASS / PASS WITH NOTES → label `status:awaiting-merge`. **Stop and wait for G2.**
9. After merge: end the session. The next task starts in a new clean session (§5.1).

### 5.1 Session policy — one task per clean session

- Every new task starts in a **fresh Claude Code session** (`/clear` or new `claude` process).
  No context carries over from a previous task; all state lives in GitHub issues/PRs and `docs/`.
- One orchestrator session handles exactly one Task ID, from grooming to the merge gate.
- Resuming the **same** task after a gate (G1 approved, PO decision posted, QA FAIL fix) may
  continue the same session or start a new one — the orchestrator re-reads issue + PR comments first.
- Subagents (PM, Engineer, QA) are always fresh contexts inside the orchestrator session.
- Session start prompt:
  `Read docs/process.md and act as orchestrator for task <TASK-ID> (issue #N if it exists).`

## 6. Orchestrator rules

- Launch each role as a subagent with its `docs/team/<role>.md` as instructions,
  the issue number, and nothing that biases the verdict (QA never gets Engineer's self-assessment as truth).
- Never groom, implement, verify, merge or close an issue yourself.
- Never move a task past G1/G2 without explicit PO action (label or comment by the human).
- Never skip grooming. Never skip QA, including for docs-only tasks.
- Engineer never closes issues; QA never edits code; nobody pushes to `main`.
- Any agent finding a spec conflict or unapproved trading assumption → comment on the issue,
  label `status:blocked`, stop. Do not resolve methodology ambiguity by guessing.
- EPIC finished → run EPIC review (`07` Prompt 7) by QA role before the next EPIC.

## 7. Stop conditions for `/goal`

Use only checkable conditions:

- `/goal groom task <ID>` — issue has `status:groomed` or `status:blocked`.
- `/goal deliver task <ID> to merge gate` — issue has `status:awaiting-merge` or `status:blocked`.

A goal never spans more than one Task ID (§5.1).

Gates G1/G2 always end the loop: the orchestrator does not wait inside `/goal` for a human.

## 8. Labels

| Group | Labels |
|---|---|
| status | `status:needs-grooming`, `status:groomed`, `status:ready`, `status:in-progress`, `status:qa`, `status:qa-failed`, `status:awaiting-merge`, `status:blocked` |
| type | `type:research`, `type:decision`, `type:code` |
| epic | `epic:A` … `epic:K` |
| flag | `methodology` — touches 4PS / risk rules (M-xxx, D-xxx); PO must check rule statuses at G1 |

Exactly one `status:*` label at any time. The agent finishing a step swaps it.

## 9. Spec references (do not duplicate — link)

| Topic | Source |
|---|---|
| Requirement statuses, agent may not invent thresholds | `00-MASTER-SPEC.md` §0.1, §0.3 |
| Definition of Ready / Done | `00-MASTER-SPEC.md` §16 |
| Verifier checklist | `05-IMPLEMENTATION-BACKLOG.md` (end) |
| Test groups, golden fixtures, release gates | `04-VALIDATION-AND-TESTING.md` |
| Rule registry M-xxx | `01-METHODOLOGY-RULEBOOK.md` §2 |
| Decisions D-xxx | `06-DECISIONS-TEMPLATE.md` |
| Forbidden without decision | `07-CLAUDE-CODE-PLAYBOOK.md` §8 |

## 10. Living docs

When a session corrects a spec or process, the responsible agent updates the doc in the same PR
and mentions it in the PR description. Process changes (this file, `team/`, template) go through PO.
