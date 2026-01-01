<!-- Sync Impact Report:
  - Version change: 1.0.0 (new)
  - All principles defined based on user requirements
  - Added sections: Code Quality, Development Workflow
  - Templates: plan-template.md (✅ aligned), spec-template.md (✅ aligned), tasks-template.md (✅ aligned)
-->

# TodoApp Constitution

## Core Principles

### I. Type Safety First
All data models MUST use Python dataclasses with explicit type hints. No implicit types, no `Any`. The Task model defines: `id: int`, `title: str`, `description: str`, `completed: bool`. Type checking enforced via static analysis tools.

### II. Zero External Dependencies
The core application depends only on the Python 3.13+ standard library. Third-party packages are prohibited unless explicitly approved and documented in pyproject.toml with justification.

### III. Single Responsibility
Every class has exactly one reason to change. Task model only holds data. TodoList class only manages task operations. Console interface only handles user I/O. No god classes, no mixed concerns.

### IV. No Global State
All state MUST be explicitly passed or instantiated. No module-level variables holding mutable state. Dependency injection preferred for testability.

### V. Clean Code Standards
Meaningful names that reveal intent. Methods limited to 20 lines where practical. Functions limited to 5 arguments. SRP violations require documented exception.

## Code Quality Standards

### Architecture Layers
- **Models**: Pure data containers, no business logic
- **Services**: TodoList class manages in-memory task operations
- **Interface**: main.py contains REPL loop and I/O handling

### Naming Conventions
- Classes: PascalCase (e.g., TodoList, Task)
- Functions/variables: snake_case (e.g., add_task, task_list)
- Constants: UPPER_SNAKE_CASE
- Acronyms: Capitalized consistently (e.g., `id`, not `Id`)

### Testing Discipline
- Unit tests for TodoList operations
- Integration tests for REPL loop
- Coverage target: 100% for service layer

## Development Workflow

### Spec-Driven Development
All features MUST originate from specifications in `specs/<feature>/spec.md`. No implementation without documented requirements. Code generation follows: spec → plan → tasks → implementation.

### Code Generation
All application code MUST be generated from artifacts. Manual coding outside spec artifacts is prohibited. Templates in `.specify/templates/` guide generation.

### UV Package Management
- pyproject.toml defines project metadata and dependencies
- uv.lock pins exact dependency versions
- Scripts use uv for reproducible environments

## Governance

The constitution supersedes all other development practices. Amendments require:
1. Documentation of proposed change
2. Review and approval
3. Migration plan for existing artifacts
4. Constitution version increment (MAJOR for breaking changes, MINOR for additions, PATCH for clarifications)

All PRs must verify compliance with these principles. Complexity must be justified.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
