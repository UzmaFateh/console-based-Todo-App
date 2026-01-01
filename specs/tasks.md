# Tasks: TodoApp Complete

**Input**: Design documents from `/specs/plan.md`
**Prerequisites**: plan.md, constitution.md

## Phase 1: Setup (Project Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create directory structure: `src/models/`, `src/services/`, `src/cli/`, `tests/unit/`, `tests/integration/`
- [ ] T002 Create `pyproject.toml` with Python 3.13+, pytest, and project metadata
- [ ] T003 Create `src/__init__.py`, `src/models/__init__.py`, `src/services/__init__.py`, `src/cli/__init__.py`
- [ ] T004 Create `tests/__init__.py`, `tests/unit/__init__.py`, `tests/integration/__init__.py`
- [ ] T005 Create `conftest.py` in tests/ for shared fixtures

---

## Phase 2: Foundation (Data Model - BLOCKS ALL USER STORIES)

**Purpose**: Core infrastructure that all user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 [P] Create `src/models/task.py` with Task dataclass (id: int, title: str, description: str, completed: bool)
- [ ] T007 [P] Create unit tests for Task dataclass in `tests/unit/test_task.py`
  - Test task creation with all fields
  - Test task equality
  - Test task as dict conversion
- [ ] T008 Create `src/services/todo_list.py` with TodoList class
  - `__init__()`: Initialize empty task list and _next_id counter
  - `add_task(title: str, description: str = "") -> Task`
  - `get_all_tasks() -> list[Task]`
  - `get_task_by_id(task_id: int) -> Task | None`
- [ ] T009 Create unit tests for TodoList foundational methods in `tests/unit/test_todo_list.py`
  - Test add_task with and without description
  - Test get_all_tasks returns sorted by ID
  - Test get_task_by_id returns correct task
  - Test get_task_by_id returns None for invalid ID

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: Add Task Feature (US1 from add-task spec) MVP

**Goal**: Users can add tasks with title and optional description

**Independent Test**: Enter "add Buy milk - desc:For breakfast" → verify task created with ID 1, correct fields, confirmation message

- [ ] T010 [P] [Add] Add tests for TodoList.add_task in `tests/unit/test_todo_list.py`
  - Test ID auto-increment (1, 2, 3...)
  - Test completed is False by default
  - Test empty description defaults to ""
- [ ] T011 [P] [Add] Implement `add_task` method in TodoList (already listed in T008, ensure complete)
- [ ] T012 [P] [Add] Create `src/cli/parser.py` with `parse_add_command(input_line: str) -> tuple[str, str] | None`
  - Parse "add <title> [- desc:<description>]"
  - Return (title, description) tuple or None if invalid
- [ ] T013 [Add] Create parser tests in `tests/unit/test_parser.py`
  - Test add with description
  - Test add without description
  - Test add with empty title (should return None)
  - Test add with only "- desc:" (should return None)
- [ ] T014 [Add] Implement add command in REPL (src/cli/repl.py)
  - Call parse_add_command
  - Call todo_list.add_task
  - Print confirmation: "Task <ID> added: <title>"
  - Print error on validation failure

**Checkpoint**: Add task feature complete and testable

---

## Phase 4: View Tasks Feature (US1 from view-tasks spec) MVP

**Goal**: Users can view all tasks in formatted list

**Independent Test**: Add tasks → enter "list" → verify formatted output with [ ]/[x] markers

- [ ] T015 [P] [View] Add tests for TodoList viewing in `tests/unit/test_todo_list.py`
  - Test get_all_tasks returns tasks sorted by ID
  - Test empty list behavior
- [ ] T016 [P] [View] Extend parser with `parse_view_command(input_line: str) -> bool`
  - Accept "list" or "view" (case-insensitive)
  - Return True if matches, False otherwise
- [ ] T017 [P] [View] Add parser tests for view command
- [ ] T018 [View] Implement view command in REPL
  - Call todo_list.get_all_tasks()
  - Format output: `[ ] <ID>. <title> (<description>)` or `[x] <ID>. <title>`
  - Print "No tasks yet." if empty

**Checkpoint**: View tasks feature complete

---

## Phase 5: Complete/Toggle Feature (US1 from mark-complete spec) MVP

**Goal**: Users can mark tasks as complete or incomplete

**Independent Test**: Add task → enter "complete 1" → verify task shows [x] in list

- [ ] T019 [P] [Complete] Add toggle_task method to TodoList in `src/services/todo_list.py`
  - Find task by ID
  - Toggle completed status
  - Return updated Task
  - Raise ValueError if ID not found
- [ ] T020 [P] [Complete] Add tests for toggle_task in `tests/unit/test_todo_list.py`
  - Test incomplete → complete
  - Test complete → incomplete
  - Test invalid ID raises error
- [ ] T021 [P] [Complete] Extend parser with `parse_complete_command(input_line: str) -> int | None`
  - Accept "complete <ID>" or "toggle <ID>"
  - Return ID as int or None if invalid
- [ ] T022 [P] [Complete] Add parser tests for complete command
- [ ] T023 [Complete] Implement complete command in REPL
  - Call parse_complete_command
  - Call todo_list.toggle_task
  - Print: "Task <ID> marked as complete" or "Task <ID> marked as incomplete"
  - Print error on invalid ID

**Checkpoint**: Complete/toggle feature complete

---

## Phase 6: Update Task Feature (US1 from update-task spec)

**Goal**: Users can update task title and/or description

**Independent Test**: Add task → enter "update 1 New Title - desc:New desc" → verify task updated

- [ ] T024 [P] [Update] Add update_task method to TodoList in `src/services/todo_list.py`
  - Find task by ID
  - Update title (required)
  - Update description only if provided
  - Return updated Task
  - Raise ValueError if ID not found or title empty
- [ ] T025 [P] [Update] Add tests for update_task in `tests/unit/test_todo_list.py`
  - Test update title and description
  - Test update title only (keep description)
  - Test empty title raises error
  - Test invalid ID raises error
- [ ] T026 [P] [Update] Extend parser with `parse_update_command(input_line: str) -> tuple[int, str, str | None] | None`
  - Parse "update <ID> <title> [- desc:<description>]"
  - Return (ID, title, description_or_None) or None
- [ ] T027 [P] [Update] Add parser tests for update command
- [ ] T028 [Update] Implement update command in REPL
  - Call parse_update_command
  - Call todo_list.update_task
  - Print: "Task <ID> updated."
  - Print error on validation failure

**Checkpoint**: Update task feature complete

---

## Phase 7: Delete Task Feature (US1 from delete-task spec)

**Goal**: Users can delete tasks by ID

**Independent Test**: Add task → enter "delete 1" → verify task removed, IDs unchanged

- [ ] T029 [P] [Delete] Add delete_task method to TodoList in `src/services/todo_list.py`
  - Find task by ID
  - Remove from list
  - Return True if deleted, False if not found
- [ ] T030 [P] [Delete] Add tests for delete_task in `tests/unit/test_todo_list.py`
  - Test delete existing task
  - Test delete non-existent ID returns False
  - Test remaining tasks have unchanged IDs
- [ ] T031 [P] [Delete] Extend parser with `parse_delete_command(input_line: str) -> int | None`
  - Parse "delete <ID>"
  - Return ID as int or None if invalid
- [ ] T032 [P] [Delete] Add parser tests for delete command
- [ ] T033 [Delete] Implement delete command in REPL
  - Call parse_delete_command
  - Call todo_list.delete_task
  - Print: "Task <ID> deleted."
  - Print error on invalid ID

**Checkpoint**: Delete task feature complete

---

## Phase 8: Help and Exit Commands

**Goal**: Users can get help and exit the application

- [ ] T034 [P] [Help] Extend parser with `parse_help_command(input_line: str) -> bool`
  - Accept "help"
  - Return True if matches
- [ ] T035 [P] [Exit] Extend parser with `parse_exit_command(input_line: str) -> bool`
  - Accept "exit" or "quit"
  - Return True if matches
- [ ] T036 [Help] Implement help command in REPL
  - Display all commands with syntax:
    - `add <title> [- desc:<description>]`
    - `list` | `view`
    - `complete <ID>` | `toggle <ID>`
    - `update <ID> <title> [- desc:<description>]`
    - `delete <ID>`
    - `help`
    - `exit` | `quit`
- [ ] T037 [Exit] Implement exit/quit in REPL
  - Break loop and return from run_repl

**Checkpoint**: Help and exit commands complete

---

## Phase 9: REPL Integration and Entry Point

**Goal**: Complete interactive console application

- [ ] T038 [REPL] Implement main REPL loop in `src/cli/repl.py`
  - Print "> " prompt
  - Read input line
  - Dispatch to appropriate handler
  - Handle empty input (re-prompt)
  - Handle unknown commands (error message)
- [ ] T039 [REPL] Create `main.py` entry point
  - Instantiate TodoList
  - Call run_repl
  - Use if __name__ == "__main__": pattern
- [ ] T040 [REPL] Create integration tests in `tests/integration/test_cli.py`
  - Test full add → list → complete → list → delete workflow
  - Test error handling for invalid commands
  - Test exit/quit terminates loop

---

## Phase 10: Polish

**Purpose**: Code quality and validation

- [ ] T041 [P] Run type checking (mypy or equivalent)
- [ ] T042 [P] Verify all files have correct imports in `__init__.py`
- [ ] T043 Run full test suite and ensure 100% pass
- [ ] T044 [P] Verify pyproject.toml is complete with scripts entry point
- [ ] T045 Test application runs: `python main.py`

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| 1. Setup | None | Phase 2 |
| 2. Foundation | Phase 1 | Phases 3-10 |
| 3-8. Features | Phase 2 | Phase 9 |
| 9. REPL | Phases 3-8 | Phase 10 |
| 10. Polish | Phases 1-9 | None |

### User Story Dependencies

All features depend on Phase 2 (Foundation). Features can proceed in parallel after Foundation.

### Within Each Feature

1. Tests written first (RED)
2. Implementation (GREEN)
3. Refactor if needed (REFACTOR)

---

## Parallel Execution

Tasks marked [P] can run in parallel:
- T006, T007 (Task model + tests)
- T010-T013 (Add feature tests + parser)
- T015-T017 (View feature)
- T019-T022 (Complete feature)
- T024-T027 (Update feature)
- T029-T032 (Delete feature)
- T034-T037 (Help/Exit)
- T041, T042, T044 (Polish tasks)

---

## Implementation Strategy

### MVP First (Phases 1-3 + REPL basic)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundation (CRITICAL)
3. Complete Phase 3: Add Task
4. Add basic REPL (just add + exit)
5. **STOP and VALIDATE**: Can add tasks and exit

### Incremental Delivery

After MVP:
- Phase 4: View Tasks → Can see tasks
- Phase 5: Complete → Can mark done
- Phase 6: Update → Can edit tasks
- Phase 7: Delete → Can remove tasks
- Phase 8: Help → Can get assistance
- Phase 9: Full REPL → All commands integrated
- Phase 10: Polish → Production ready

---

## Files Summary

| Task Range | Files Created |
|------------|---------------|
| T001-T005 | Project structure, pyproject.toml |
| T006-T009 | Task model, TodoList foundation, unit tests |
| T010-T014 | Add command (parser + REPL) |
| T015-T018 | View command (parser + REPL) |
| T019-T023 | Complete command (service + parser + REPL) |
| T024-T028 | Update command (service + parser + REPL) |
| T029-T033 | Delete command (service + parser + REPL) |
| T034-T037 | Help and Exit commands |
| T038-T040 | REPL loop, main.py, integration tests |
| T041-T045 | Polish and validation |

---

## Test Reference

| Test File | What It Covers |
|-----------|----------------|
| tests/unit/test_task.py | Task dataclass |
| tests/unit/test_todo_list.py | TodoList service methods |
| tests/unit/test_parser.py | Command parsing (all commands) |
| tests/integration/test_cli.py | Full REPL workflow |
| tests/conftest.py | Shared fixtures |
