# Development Guidelines

## Development Process

Work follows the agent-team process in `docs/process.md` (PM → PO gate → Engineer → QA → PO merge).
One task per clean Claude session. Start a session with:
`Read docs/process.md and act as orchestrator for task <TASK-ID>.`

## Documents (read when relevant)

| Read | When |
|---|---|
| `docs/process.md` | always, at session start — roles, graph, gates, labels |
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

## Dependency Management (Backend)

For backend, use uv for dependency management. Useful commands:

```bash
uv sync
uv add <PACKAGE-NAME>
uv run python <PYTHON-FILE>
```

## Git Workflow

### Branch Strategy
- **Create a separate branch for each task/feature**
- Branch naming convention: `feature/<task-name>` or `fix/<issue-name>`
- Always start from the latest main/master branch
- Example: `git checkout -b feature/add-user-authentication`

### Commit Guidelines
- Commit code regularly with clear, descriptive messages
- Use conventional commit format: `type(scope): description`
  - Examples: `feat(api): add user endpoint`, `fix(auth): resolve token expiration`
- Commit after completing logical units of work, not just at task end

### Workflow Steps
1. Create a new branch for the task
2. Implement changes following SOLID principles
3. Commit regularly with meaningful messages
4. Test the implementation
5. Push branch and create pull request when ready

## SOLID Principles

Follow SOLID principles for all code:

### S - Single Responsibility Principle
- Each class/module should have one reason to change
- One class = one responsibility
- Split large classes into smaller, focused ones
- Example: Separate data validation from business logic from data access

### O - Open/Closed Principle
- Open for extension, closed for modification
- Use inheritance, composition, and interfaces to extend behavior
- Avoid modifying existing tested code; add new code instead
- Use abstract base classes and protocols (Python) or interfaces (TypeScript)

### L - Liskov Substitution Principle
- Derived classes must be substitutable for their base classes
- Child classes should not break parent class contracts
- Ensure overridden methods maintain expected behavior
- Avoid strengthening preconditions or weakening postconditions

### I - Interface Segregation Principle
- Many specific interfaces are better than one general interface
- Clients should not depend on methods they don't use
- Split large interfaces into smaller, role-specific ones
- Use protocols/interfaces to define minimal contracts

### D - Dependency Inversion Principle
- Depend on abstractions, not concrete implementations
- High-level modules should not depend on low-level modules
- Use dependency injection
- Define interfaces/protocols for dependencies
- Example: Pass repository interface to service, not concrete database class

## Code Organization Best Practices

- Use dependency injection for testability
- Favor composition over inheritance
- Keep functions small and focused
- Write self-documenting code with clear naming
- Separate concerns: routes → controllers → services → repositories
- Handle errors at appropriate levels
- Write unit tests for business logic
- Document complex logic and public APIs