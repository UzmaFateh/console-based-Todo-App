# Feature Specification: Mark Task Complete

**Feature Branch**: `001-mark-complete`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "mark-complete Feature: Mark task as complete/incomplete User command: complete <ID> or toggle <ID> Behavior: - Find task by ID - Toggle completed status - Print: "Task <ID> marked as complete" or "Task <ID> marked as incomplete" - Error if ID not found"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Mark Incomplete Task as Complete (Priority: P1)

As a user, I want to mark an incomplete task as complete so that I can track my progress on tasks.

**Why this priority**: This is the primary use case - users need to mark tasks as done to feel accomplishment and track progress.

**Independent Test**: Can be fully tested by adding a task then running "complete 1" and verifying task shows [x] in list and confirmation message appears.

**Acceptance Scenarios**:

1. **Given** task 1 exists with completed=False, **When** user enters `complete 1`, **Then** task 1.completed becomes True and system prints "Task 1 marked as complete"
2. **Given** task 1 exists with completed=False, **When** user enters `toggle 1`, **Then** task 1.completed becomes True and system prints "Task 1 marked as complete"
3. **Given** task 1 is marked complete, **When** user views task list, **Then** task 1 appears with [x] indicator

---

### User Story 2 - Mark Complete Task as Incomplete (Priority: P1)

As a user, I want to unmarked a completed task so that I can reinstate tasks that were marked done by mistake.

**Why this priority**: Provides correction capability for accidental completion marks, essential for usability.

**Independent Test**: Can be fully tested by completing a task then running "toggle 1" and verifying task shows [ ] in list.

**Acceptance Scenarios**:

1. **Given** task 1 exists with completed=True, **When** user enters `complete 1`, **Then** task 1.completed becomes False and system prints "Task 1 marked as incomplete"
2. **Given** task 1 exists with completed=True, **When** user enters `toggle 1`, **Then** task 1.completed becomes False and system prints "Task 1 marked as incomplete"
3. **Given** task 1 is unmarked, **When** user views task list, **Then** task 1 appears with [ ] indicator

---

### User Story 3 - Error on Invalid ID (Priority: P1)

As a user, I want clear feedback when I try to complete a non-existent task so that I know I made a mistake.

**Why this priority**: Prevents confusion and guides user to use correct IDs.

**Independent Test**: Can be fully tested by attempting to complete a non-existent ID and verifying error message.

**Acceptance Scenarios**:

1. **Given** no task with ID 99 exists, **When** user enters `complete 99`, **Then** system displays error message and no task state changes
2. **Given** no task with ID 99 exists, **When** user enters `toggle 99`, **Then** system displays error message and no task state changes
3. **Given** tasks exist with IDs 1-3, **When** user enters `complete 5`, **Then** error message indicates ID not found

---

### User Story 4 - Using Alternate Command (Priority: P2)

As a user, I want to use either "complete" or "toggle" command so that I can use whichever feels more natural.

**Why this priority**: Provides user flexibility with command naming conventions.

**Independent Test**: Can be tested by using both commands and verifying identical behavior.

**Acceptance Scenarios**:

1. **Given** task 1 exists with completed=False, **When** user enters `complete 1`, **Then** behavior is identical to `toggle 1`
2. **Given** task 1 exists with completed=True, **When** user enters `toggle 1`, **Then** behavior is identical to `complete 1`

---

### Edge Cases

- What happens when ID is 0 or negative?
- What happens when ID is not a number (e.g., "complete abc")?
- What happens with very large IDs beyond task count?
- What happens with floating point IDs (e.g., "complete 1.5")?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST respond to "complete <ID>" command
- **FR-002**: System MUST respond to "toggle <ID>" command
- **FR-003**: System MUST find task by exact ID match
- **FR-004**: System MUST toggle task.completed status (True→False, False→True)
- **FR-005**: System MUST print "Task <ID> marked as complete" when toggling from incomplete to complete
- **FR-006**: System MUST print "Task <ID> marked as incomplete" when toggling from complete to incomplete
- **FR-007**: System MUST display error message when specified ID does not exist
- **FR-008**: System MUST NOT modify any task state when ID not found
- **FR-009**: System MUST validate ID is a positive integer
- **FR-010**: System MUST handle non-numeric ID input with appropriate error message

### Key Entities

- **Task**: Represents a todo item with attributes id (int), title (str), description (str), completed (bool)
- **TodoList**: Collection providing find-by-ID capability and task status update

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can mark incomplete tasks as complete using either command
- **SC-002**: Users can mark complete tasks as incomplete using either command
- **SC-003**: Users receive immediate feedback with appropriate message after status change
- **SC-004**: Users receive clear error message when specifying non-existent ID
- **SC-005**: Task status correctly reflects in view output ( [ ] for incomplete, [x] for complete)
- **SC-006**: Invalid ID input is handled gracefully with helpful error message

## Assumptions

- ID is always a positive integer (1, 2, 3, ...)
- Both commands (complete, toggle) behave identically
- Error message for non-existent ID is user-friendly (e.g., "Task <ID> not found")
- Error message for invalid input (non-numeric) is user-friendly
- No batch operations (only single ID per command)

## Out of Scope

- Bulk marking multiple tasks complete/incomplete
- Marking all tasks complete at once
- Undo functionality for completion toggle
- Filtering view by completion status
- Sorting tasks by completion status
- Recurring tasks or repeated completions
