# Implementation Plan: TodoApp Complete

**Date**: 2025-12-31
**Scope**: Complete TodoApp with all 6 features

## Summary

Build a Python 3.13+ in-memory console todo application using dataclasses with type hints. The application provides a REPL interface for managing tasks with CRUD operations: add, view, complete, update, and delete. All state is held in memory with no external dependencies beyond the Python standard library. The implementation follows clean code principles with single responsibility and no global state.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory list (no persistence)
**Testing**: pytest (standard library unittest as fallback)
**Target Platform**: Terminal/CLI (cross-platform Python)
**Project Type**: Single console application
**Performance Goals**: Sub-second response time for all operations
**Constraints**: Type hints required, dataclasses for models, no global state
**Scale/Scope**: Single-user session, dozens of tasks

## Constitution Check

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Type Safety First | PASS | All dataclasses use explicit type hints |
| II. Zero External Dependencies | PASS | Standard library only |
| III. Single Responsibility | PASS | Models, services, CLI are separate layers |
| IV. No Global State | PASS | State passed explicitly via TodoList |
| V. Clean Code Standards | PASS | Meaningful names, short methods planned |

## Project Structure

```text
.
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_list.py     # TodoList service class
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── parser.py        # Command parsing utilities
│   │   └── repl.py          # REPL loop and command dispatch
│   └── __init__.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   │   ├── test_task.py
│   │   └── test_todo_list.py
│   └── integration/
│       └── test_cli.py
├── pyproject.toml
└── main.py                  # Entry point
```

**Structure Decision**: Single project with three layers:
- `models/`: Pure data containers (Task dataclass)
- `services/`: Business logic (TodoList class)
- `cli/`: User interface (parser, REPL)

## Data Model

### Task (dataclass)

```python
@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool
```

### TodoList (service class)

```python
class TodoList:
    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and add a new task with auto-incremented ID."""

    def get_all_tasks(self) -> list[Task]:
        """Return all tasks sorted by ID."""

    def get_task_by_id(self, task_id: int) -> Task | None:
        """Find task by ID."""

    def update_task(self, task_id: int, title: str, description: str | None) -> Task:
        """Update task title and optionally description."""

    def toggle_task(self, task_id: int) -> Task:
        """Toggle completed status of a task."""

    def delete_task(self, task_id: int) -> bool:
        """Remove task by ID. Returns True if deleted."""
```

## Module Breakdown

### 1. models/task.py

**Responsibility**: Pure data container for Task

**Public API**:
```python
@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool
```

**Constraints**: No methods, no business logic

### 2. services/todo_list.py

**Responsibility**: Task management operations

**Public API**:
- `add_task(title: str, description: str = "") -> Task`
- `get_all_tasks() -> list[Task]`
- `get_task_by_id(task_id: int) -> Task | None`
- `update_task(task_id: int, title: str, description: str | None) -> Task`
- `toggle_task(task_id: int) -> Task`
- `delete_task(task_id: int) -> bool`

**Internal State**:
- `_tasks: list[Task]` - task collection
- `_next_id: int` - ID counter

### 3. cli/parser.py

**Responsibility**: Parse user input into structured commands

**Public API**:
```python
@dataclass
class ParsedCommand:
    verb: str
    args: str

def parse_command(input_line: str) -> ParsedCommand | None:
    """Parse command line into verb and remaining args."""
```

**Command Formats**:
- `add <title> [- desc:<description>]`
- `list` | `view`
- `complete <ID>` | `toggle <ID>`
- `update <ID> <title> [- desc:<description>]`
- `delete <ID>`
- `help`
- `exit` | `quit`

### 4. cli/repl.py

**Responsibility**: REPL loop and command dispatch

**Public API**:
```python
def run_repl(todo_list: TodoList) -> None:
    """Run the interactive command loop."""
```

**Loop Logic**:
1. Print prompt `"> "`
2. Read input line
3. Parse command
4. Dispatch to TodoList service
5. Display result/error
6. Repeat until `exit` or `quit`

### 5. main.py

**Responsibility**: Application entry point

```python
def main() -> None:
    todo_list = TodoList()
    run_repl(todo_list)
```

## Implementation Order

| Phase | Features | Dependencies | Files Created |
|-------|----------|--------------|---------------|
| 1 | Task model, TodoList service | None | task.py, todo_list.py |
| 2 | Add task feature | Phase 1 | parser.py, add tests |
| 3 | View tasks feature | Phase 1 | parser.py update, view tests |
| 4 | Complete/toggle feature | Phase 1 | parser.py update, complete tests |
| 5 | Update task feature | Phase 1 | parser.py update, update tests |
| 6 | Delete task feature | Phase 1 | parser.py update, delete tests |
| 7 | Help command | Phases 2-6 | parser.py update, help tests |
| 8 | REPL integration | All above | repl.py, main.py |
| 9 | End-to-end tests | All above | integration tests |

**Critical Path**: Phase 1 (data model) is prerequisite for all other phases.

## Command Reference

### Add Command
```
add <title> [- desc:<description>]
```
- Extract title (before " - desc:")
- Extract description if provided
- Auto-generate ID starting from 1
- Set completed=False
- Output: `Task <ID> added: <title>`

### List/View Command
```
list | view
```
- Sort tasks by ID ascending
- Format: `[ ] <ID>. <title> (<description>)` or `[x] <ID>. <title>`
- Empty state: `No tasks yet.`

### Complete/Toggle Command
```
complete <ID> | toggle <ID>
```
- Find task by ID
- Toggle completed status
- Output: `Task <ID> marked as complete/incomplete`
- Error: `Task <ID> not found.`

### Update Command
```
update <ID> <title> [- desc:<description>]
```
- Find task by ID
- Update title (required)
- Update description if `- desc:` provided, else keep existing
- Output: `Task <ID> updated.`
- Error: `Error: Title cannot be empty.` or `Task <ID> not found.`

### Delete Command
```
delete <ID>
```
- Find task by ID
- Remove from collection
- Output: `Task <ID> deleted.`
- Error: `Task <ID> not found.`
- No ID re-indexing

### Help Command
```
help
```
- Display all commands with syntax

### Exit Command
```
exit | quit
```
- Break REPL loop and exit

## Error Handling

| Scenario | Message |
|----------|---------|
| Empty title | `Error: Title cannot be empty.` |
| ID not found | `Task <ID> not found.` |
| Invalid ID format | `Error: Invalid ID.` |
| Unknown command | `Error: Unknown command. Type 'help' for available commands.` |
| Missing arguments | `Error: Missing required arguments.` |

## Testing Strategy

### Unit Tests (tests/unit/)

| File | Coverage |
|------|----------|
| test_task.py | Task dataclass creation and attributes |
| test_todo_list.py | All TodoList methods |

### Integration Tests (tests/integration/)

| File | Coverage |
|------|----------|
| test_cli.py | Full command flow, error cases |

### Test Examples

```python
# Unit: Add task
def test_add_task_with_description():
    todo_list = TodoList()
    task = todo_list.add_task("Buy milk", "For breakfast")
    assert task.id == 1
    assert task.title == "Buy milk"
    assert task.description == "For breakfast"
    assert task.completed is False

# Integration: Full workflow
def test_complete_workflow():
    todo_list = TodoList()
    # Add
    todo_list.add_task("Task 1", "Description")
    # View
    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 1
    # Complete
    todo_list.toggle_task(1)
    assert tasks[0].completed is True
    # Delete
    todo_list.delete_task(1)
    assert len(todo_list.get_all_tasks()) == 0
```

## Key Decisions

| Decision | Rationale |
|----------|-----------|
| Dataclass for Task | Immutable data container, type hints required by constitution |
| List for task storage | Simple, in-memory, supports O(1) append, O(n) search by ID |
| ID counter in TodoList | Centralized ID generation, no global state |
| Parser separate from REPL | Single responsibility, testable parsing logic |
| Case-insensitive commands | Better UX, matches common CLI conventions |
| No ID re-indexing on delete | Preserves ID references, simpler implementation |

## Risk Analysis

| Risk | Impact | Mitigation |
|------|--------|------------|
| Parser complexity | Medium | Test each command format thoroughly |
| Edge cases in parsing | Low | Whitespace handling, empty input |
| State management errors | Medium | Immutable Task, controlled mutations in TodoList |

## Files Summary

| File | Purpose | Lines (est.) |
|------|---------|--------------|
| src/models/task.py | Task dataclass | 15 |
| src/services/todo_list.py | Task operations | 80 |
| src/cli/parser.py | Command parsing | 60 |
| src/cli/repl.py | REPL loop | 50 |
| main.py | Entry point | 10 |
| tests/unit/test_task.py | Task tests | 30 |
| tests/unit/test_todo_list.py | Service tests | 80 |
| tests/integration/test_cli.py | CLI tests | 60 |
| **Total** | | **~385** |

## Next Steps

1. Run `/sp.tasks` to generate implementation tasks
2. Implement in order: Task → TodoList → CLI → REPL
3. Follow Red-Green-Refactor cycle
4. Verify all acceptance scenarios from specs
