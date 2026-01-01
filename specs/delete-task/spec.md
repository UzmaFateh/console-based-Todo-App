# Feature Specification: Delete Task

**Feature Branch**: `001-delete-task`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "delete-task Feature: Delete a task User command: delete <ID> Behavior: - Remove task by ID - Print: "Task <ID> deleted" - Error if ID not found - IDs remain unchanged (no re-indexing)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Delete Existing Task (Priority: P1)

As a user, I want to delete a task I no longer need so that my task list stays focused on active items.

**Why this priority**: Task deletion is essential for managing clutter - users need to remove obsolete or completed tasks.

**Independent Test**: Can be fully tested by creating tasks, running "delete 1", and verifying task is removed from list.

**Acceptance Scenarios**:

1. **Given** tasks with IDs 1, 2, 3 exist, **When** user enters `delete 2`, **Then** task 2 is removed from the list and system prints "Task 2 deleted"
2. **Given** tasks with IDs 1, 2, 3 exist, **When** user views list after deletion, **Then** only tasks 1 and 3 are displayed
3. **Given** task 2 was deleted, **When** user enters `delete 2` again, **Then** error message is displayed (ID no longer exists)

---

### User Story 2 - Error on Invalid ID (Priority: P1)

As a user, I want clear feedback when I try to delete a non-existent task so that I know to use a valid ID.

**Why this priority**: Prevents confusion and guides user to correct behavior.

**Independent Test**: Can be tested by attempting to delete non-existent ID and verifying error message.

**Acceptance Scenarios**:

1. **Given** no task with ID 99 exists, **When** user enters `delete 99`, **Then** system displays error message and no task state changes
2. **Given** tasks exist with IDs 1-3, **When** user enters `delete 5`, **Then** error message indicates ID not found
3. **Given** tasks exist, **When** user attempts to delete non-existent ID, **Then** existing tasks remain unaffected

---

### User Story 3 - ID Stability After Deletion (Priority: P1)

As a user, I want remaining task IDs to stay the same after deletion so that my references to task IDs remain valid.

**Why this priority**: Prevents confusion - IDs serve as stable references across the session.

**Independent Test**: Can be tested by deleting task 2 and verifying tasks 1 and 3 still have IDs 1 and 3.

**Acceptance Scenarios**:

1. **Given** tasks 1, 2, 3 exist, **When** user deletes task 2, **Then** task 1 retains ID 1, task 3 retains ID 3
2. **Given** task 2 was deleted, **When** user adds a new task, **Then** new task gets ID 4 (next available, not 2)
3. **Given** tasks 1, 2, 3 exist, **When** user deletes task 1, **Then** remaining tasks show IDs 2 and 3 (not re-indexed to 1 and 2)

---

### User Story 4 - Delete Last Task (Priority: P2)

As a user, I want to delete the last task and see the empty state message so that I know my list is empty.

**Why this priority**: Edge case handling ensures consistent behavior across all scenarios.

**Independent Test**: Can be tested by deleting all tasks and verifying "No tasks yet." message.

**Acceptance Scenarios**:

1. **Given** only task 1 exists, **When** user enters `delete 1`, **Then** task is removed and subsequent "list" command shows "No tasks yet."
2. **Given** task list becomes empty, **When** user enters `delete 1` (stale reference), **Then** error message indicates ID not found

---

### Edge Cases

- What happens when ID is 0 or negative?
- What happens when ID is not a number (e.g., "delete abc")?
- What happens with very large IDs beyond task count?
- What happens when deleting a completed task vs incomplete task?
- What happens with concurrent deletion attempts (not applicable for single-user CLI)?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST respond to "delete <ID>" command
- **FR-002**: System MUST find task by exact ID match
- **FR-003**: System MUST remove task from the TodoList when found
- **FR-004**: System MUST print "Task <ID> deleted" after successful deletion
- **FR-005**: System MUST display error message when specified ID does not exist
- **FR-006**: System MUST NOT modify remaining task IDs after deletion
- **FR-007**: System MUST NOT affect other tasks when one is deleted
- **FR-008**: System MUST validate ID is a positive integer
- **FR-009**: System MUST handle non-numeric ID input with appropriate error message

### Key Entities

- **Task**: Represents a todo item with attributes id (int), title (str), description (str), completed (bool)
- **TodoList**: Collection providing find-by-ID capability and task removal

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can delete a task by its ID
- **SC-002**: Users receive immediate confirmation "Task <ID> deleted" after successful deletion
- **SC-003**: Users receive clear error message when specifying non-existent ID
- **SC-004**: Deleted task no longer appears in task list
- **SC-005**: Remaining task IDs stay unchanged after deletion
- **SC-006**: New tasks receive new unique IDs (not recycled)
- **SC-007**: Invalid ID input is handled gracefully with helpful error message

## Assumptions

- ID is always a positive integer (1, 2, 3, ...)
- Error message for non-existent ID: "Task <ID> not found."
- Error message for invalid input: "Error: Invalid ID."
- No confirmation prompt required before deletion (irreversible action)
- No undo functionality for deleted tasks
- ID counter continues incrementing (deleted IDs not reused)

## Out of Scope

- Undo of delete operation
- Soft delete or trash/restore functionality
- Bulk deletion of multiple tasks
- Deletion confirmation prompt
- Recovery of accidentally deleted tasks
- Archive of deleted tasks
