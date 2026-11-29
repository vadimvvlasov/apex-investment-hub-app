# Development Guidelines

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