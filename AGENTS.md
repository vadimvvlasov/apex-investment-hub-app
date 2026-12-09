# Development Guidelines

## Development Process

Work follows the agent-team process in `docs/process.md` (PM → PO gate → Engineer → QA → PO merge).
One task per clean Claude session. Start a session with:
`Read docs/process.md and act as orchestrator for task <TASK-ID>.`
Shared checkable conventions: `docs/tasks.md`.

## Documents (read when relevant, only the sections you need)

| Read | When |
|---|---|
| `docs/process.md` | always, at session start — roles, lifecycle, gates, labels |
| `docs/tasks.md` | always — conventions QA enforces |
| `docs/team/<role>.md` | when acting as / launching that role |
| `docs/task-template.md` | grooming or reviewing an issue |
| `docs/00-MASTER-SPEC.md` | product scope, requirement statuses (§0), DoR/DoD (§16) |
| `docs/01-METHODOLOGY-RULEBOOK.md` | any 4PS / entry / stop / risk rule (M-xxx) |
| `docs/02-ARCHITECTURE-AND-DATA.md` | architecture, persistence, provider adapters, indicators |
| `docs/03-UX-UI-SPEC.md` | any UI task |
| `docs/04-VALIDATION-AND-TESTING.md` | writing or verifying tests, golden fixtures, release gates |
| `docs/05-IMPLEMENTATION-BACKLOG.md` | picking/grooming a Task ID; verifier checklist |
| `docs/06-DECISIONS-TEMPLATE.md` | any D-xxx decision |
| `docs/07-CLAUDE-CODE-PLAYBOOK.md` | setup, EPIC order (§7), forbidden actions (§8) |
| `docs/The Stock Market Blueprint.pdf` | primary 4PS source for research tasks |

Specs live directly in `docs/` (older text may say `docs/spec/`).
V1 Lovable draft `../apex-investment-hub/` is a read-only reference; never copy its mock data or thresholds as canonical.

## Hard Rules

- Never invent trading thresholds or upgrade rule statuses; only the Product Owner accepts decisions.
- No mock fallback on provider failure. No synthetic data presented as real history.
- No trading rules in UI components; domain logic stays framework-independent.
- Never push to `main`; never merge PRs (Product Owner does).

## Stack

- Research sandbox / backend: `uv` (`uv sync`, `uv add <pkg>`, `uv run pytest`).
- Frontend (when created): `bun`.

## Code

- Branch `feature/<task-id>-<slug>` off latest `main`; conventional commits `type(scope): description`; commit per logical unit.
- SOLID, dependency injection, small focused functions; routes → services → repositories; unit tests for business logic.
