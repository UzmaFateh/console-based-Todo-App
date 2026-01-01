# Feature Specification: Update Task

**Feature Branch**: `001-update-task`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "update-task Feature: Update task title or description User command: update <ID> <new title> - desc:<new description> Example: - update 1 Buy groceries - desc:Milk, eggs, bread Behavior: - Update title and/or description if provided - Keep existing values if not provided in command - Print confirmation - Error if ID not found or title empty"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Update Title and Description (Priority: P1)

As a user, I want to update both the title and description of a task so that I can refine task details as my needs change.

**Why this priority**: This is the primary use case for task refinement - users often need to correct or improve both title and description.

**Independent Test**: Can be fully tested by creating a task, running "update 1 New Title - desc:New desc", and verifying both fields are updated.

**Acceptance Scenarios**:

1. **Given** task 1 has title "Buy milk" and description "For breakfast", **When** user enters `update 1 Buy groceries - desc:Milk, eggs, bread`, **Then** task 1.title becomes "Buy groceries" and task 1.description becomes "Milk, eggs, bread"
2. **Given** task 1 exists, **When** user updates both fields, **Then** system prints confirmation message
3. **Given** task 1 exists, **When** user views task after update, **Then** updated title and description are displayed

---

### User Story 2 - Update Title Only (Priority: P1)

As a user, I want to update just the title of a task without changing the description so that I can fix typos or clarify the task name.

**Why this priority**: Title corrections are common and should not require re-entering the description.

**Independent Test**: Can be fully tested by creating a task, running "update 1 New Title", and verifying title changes but description stays the same.

**Acceptance Scenarios**:

1. **Given** task 1 has title "Buy milk" and description "For breakfast", **When** user enters `update 1 Buy groceries`, **Then** task 1.title becomes "Buy groceries" and task 1.description remains "For breakfast"
2. **Given** task 1 exists, **When** user updates title only, **Then** system prints confirmation message

---

### User Story 3 - Error on Empty Title (Priority: P1)

As a user, I want clear feedback when I try to update a task with an empty title so that I understand validation rules.

**Why this priority**: Prevents invalid data and provides guidance on correct usage.

**Independent Test**: Can be tested by attempting "update 1" or "update 1 " and verifying error message.

**Acceptance Scenarios**:

1. **Given** task 1 exists, **When** user enters `update 1` (no title), **Then** system displays error "Error: Title cannot be empty" and no changes are made
2. **Given** task 1 exists, **When** user enters `update 1   ` (whitespace only), **Then** system displays error "Error: Title cannot be empty" and no changes are made
3. **Given** task 1 exists, **When** title validation fails, **Then** task state remains unchanged

---

### User Story 4 - Error on Invalid ID (Priority: P1)

As a user, I want clear feedback when I try to update a non-existent task so that I know to use a valid ID.

**Why this priority**: Prevents confusion and guides user to correct behavior.

**Independent Test**: Can be tested by attempting to update non-existent ID and verifying error message.

**Acceptance Scenarios**:

1. **Given** no task with ID 99 exists, **When** user enters `update 99 New Title`, **Then** system displays error message and no task state changes
2. **Given** tasks exist with IDs 1-3, **When** user enters `update 5 New Title`, **Then** error message indicates ID not found

---

### User Story 5 - Partial Description Update (Priority: P2)

As a user, I want to update just the description while keeping the title so that I can add details without retyping the task name.

**Why this priority**: Users may want to enhance descriptions frequently without affecting the title.

**Independent Test**: Can be tested by creating a task, running "update 1 Same Title - desc:New description", and verifying description changes but title stays.

**Acceptance Scenarios**:

1. **Given** task 1 has title "Buy milk" and description "For breakfast", **When** user enters `update 1 Buy milk - desc:Milk and eggs`, **Then** task 1.title remains "Buy milk" and task 1.description becomes "Milk and eggs"
2. **Given** task 1 has description "", **When** user adds description, **Then** description becomes non-empty

---

### Edge Cases

- What happens when ID is 0 or negative?
- What happens when ID is not a number?
- What happens when title is only special characters?
- What happens when description is empty string after "- desc:" (intentional clearing)?
- What happens when command has multiple "- desc:" patterns?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST parse "update <ID> <title> [-desc:<description>]" command format
- **FR-002**: System MUST extract ID as first token after "update"
- **FR-003**: System MUST extract title as everything after ID until optional "- desc:"
- **FR-004**: System MUST extract description if "- desc:" is present, otherwise keep existing
- **FR-005**: System MUST validate title is not empty after trimming whitespace
- **FR-006**: System MUST display error "Error: Title cannot be empty" for invalid title
- **FR-007**: System MUST find task by exact ID match
- **FR-008**: System MUST display error when specified ID does not exist
- **FR-009**: System MUST update task.title with new title when valid
- **FR-010**: System MUST update task.description when "- desc:" is provided
- **FR-011**: System MUST keep existing description when "- desc:" is not provided
- **FR-012**: System MUST print confirmation message after successful update
- **FR-013**: System MUST NOT modify task state when validation fails

### Key Entities

- **Task**: Represents a todo item with attributes id (int), title (str), description (str), completed (bool)
- **TodoList**: Collection providing find-by-ID capability and task attribute updates

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can update both title and description in a single command
- **SC-002**: Users can update only title while keeping existing description
- **SC-003**: Users receive clear error when title is empty
- **SC-004**: Users receive clear error when ID does not exist
- **SC-005**: Users receive confirmation message after successful update
- **SC-006**: Updated task correctly reflects in subsequent view command
- **SC-007**: Existing description is preserved when not included in update command

## Assumptions

- Title is always required in command (after ID)
- Description is optional via "- desc:" prefix
- Title is trimmed of leading/trailing whitespace before validation
- Confirmation message format: "Task <ID> updated."
- Error for non-existent ID: "Task <ID> not found."
- Multiple "- desc:" patterns: only first one is used as description delimiter

## Out of Scope

- Updating completed status (use toggle/complete command)
- Updating only description without title (title is mandatory)
- Batch updating multiple tasks
- Undo of update operation
- History of changes
- Updating other task attributes
