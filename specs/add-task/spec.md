# Feature Specification: Add Task

**Feature Branch**: `001-add-task`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "add-task Feature: Add a new task User command: add <title> - desc:<description> Examples: - add Buy milk - desc:For breakfast - add Call mom Behavior: - Extract title (everything before ' - desc:') - Extract description if provided, otherwise empty string - Auto-generate incremental ID (starting from 1) - Create Task with completed=False - Add to TodoList - Print confirmation: 'Task <ID> added: <title>' Constraints: - Title cannot be empty (show error if missing) - Use type hints everywhere - Handle parsing robustly"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task with Description (Priority: P1)

As a user, I want to add a new task with a title and optional description so that I can track what I need to do.

**Why this priority**: This is the primary use case - users must be able to create tasks to use the todo list at all.

**Independent Test**: Can be fully tested by entering command "add Buy milk - desc:For breakfast" and verifying task appears in the list with correct title, description, and confirmation message.

**Acceptance Scenarios**:

1. **Given** the todo list is empty, **When** user enters `add Buy milk - desc:For breakfast`, **Then** a new task is created with ID 1, title "Buy milk", description "For breakfast", completed=False, and system prints "Task 1 added: Buy milk"
2. **Given** the todo list has 3 tasks, **When** user enters `add Call mom - desc:Important`, **Then** a new task is created with ID 4, title "Call mom", description "Important", completed=False, and system prints "Task 4 added: Call mom"
3. **Given** the user enters a command with multiple words in title, **When** parsing extracts title before "- desc:", **Then** the full title is preserved (e.g., "add Buy organic milk - desc:For breakfast" creates title "Buy organic milk")

---

### User Story 2 - Add Task Without Description (Priority: P1)

As a user, I want to add a task using just a title without a description so that I can quickly capture simple tasks.

**Why this priority**: Many tasks don't need descriptions - this is a common shortcut that improves usability.

**Independent Test**: Can be fully tested by entering command "add Call mom" and verifying task is created with empty description.

**Acceptance Scenarios**:

1. **Given** the user enters `add Call mom`, **When** no "- desc:" is present, **Then** a new task is created with title "Call mom", description "", and system prints "Task X added: Call mom"
2. **Given** the user enters `add   Buy milk` (extra spaces), **When** title extraction removes leading/trailing whitespace, **Then** task is created with title "Buy milk" (trimmed)

---

### User Story 3 - Error Handling for Empty Title (Priority: P1)

As a user, I want clear feedback when I try to create a task without a title so that I understand what went wrong.

**Why this priority**: Prevents invalid data and provides user-friendly error messages.

**Independent Test**: Can be fully tested by entering "add" with no title and verifying error message is shown.

**Acceptance Scenarios**:

1. **Given** the user enters `add`, **When** no title is provided, **Then** system displays error message "Error: Title cannot be empty" and no task is created
2. **Given** the user enters `add   ` (only whitespace), **When** title is empty after trimming, **Then** system displays error message "Error: Title cannot be empty" and no task is created

---

### User Story 4 - Command Format Variations (Priority: P2)

As a user, I want the command parser to handle variations in formatting so that I have flexibility in how I enter commands.

**Why this priority**: Improves user experience by being tolerant of minor input variations.

**Independent Test**: Can be tested by entering various format variations and verifying correct parsing.

**Acceptance Scenarios**:

1. **Given** the user enters `add Buy milk - desc:For breakfast`, **When** parsing extracts title and description, **Then** title="Buy milk", description="For breakfast"
2. **Given** the user enters `add Buy milk -desc:For breakfast` (no space before desc), **When** parser uses "- desc:" or "-desc:" pattern, **Then** description is still extracted correctly
3. **Given** the user enters `add Task with many words in title - desc:Some description`, **When** title is everything before "- desc:", **Then** title="Task with many words in title", description="Some description"

---

### Edge Cases

- What happens when description contains the delimiter "- desc:"? (e.g., "add Task - desc:Remember - desc:everything")
- What happens when multiple "- desc:" patterns exist in the command?
- What happens with very long titles (limit unspecified, need to define reasonable limit)?
- What happens with special characters in title or description?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST parse user input to extract title and optional description using the pattern `add <title> [- desc:<description>]`
- **FR-002**: System MUST extract title as everything before the first occurrence of " - desc:" (case-sensitive)
- **FR-003**: System MUST extract description as the text after " - desc:" if present, otherwise empty string
- **FR-004**: System MUST auto-generate sequential integer IDs starting from 1
- **FR-005**: System MUST create new tasks with completed=False by default
- **FR-006**: System MUST add new tasks to the TodoList task collection
- **FR-007**: System MUST print confirmation message "Task <ID> added: <title>" after successful task creation
- **FR-008**: System MUST validate title is not empty (after trimming whitespace) and show error if empty
- **FR-009**: System MUST display error message "Error: Title cannot be empty" for empty title cases
- **FR-010**: System MUST NOT create a task when validation fails
- **FR-011**: System MUST use type hints for all function signatures and data structures
- **FR-012**: System MUST handle parsing robustly without crashing on malformed input

### Key Entities

- **Task**: Represents a todo item with attributes id (int), title (str), description (str), completed (bool)
- **TodoList**: Collection managing tasks with methods to add tasks and generate incremental IDs

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully add a task with description in a single command entry
- **SC-002**: Users can successfully add a task without description in a single command entry
- **SC-003**: Users receive immediate feedback (confirmation message) after task creation
- **SC-004**: Users receive clear error message when attempting to add task without title
- **SC-005**: Task IDs are unique and sequential across the session (1, 2, 3, ...)
- **SC-006**: All task attributes (id, title, description, completed) are correctly set and retrievable

## Assumptions

- ID counter persists during session but resets when application restarts (in-memory storage)
- Task IDs increment sequentially based on highest existing ID, not just list length
- " - desc:" is case-sensitive (only lowercase matches)
- No maximum length constraint on title or description (within Python string limits)
- Empty description is stored as empty string "", not None
- Leading/trailing whitespace on title should be trimmed

## Out of Scope

- Task modification after creation
- Task deletion
- Task completion marking
- Persisting tasks to disk
- Multiple todo lists
- Task priority or due dates
- Undo/redo functionality
