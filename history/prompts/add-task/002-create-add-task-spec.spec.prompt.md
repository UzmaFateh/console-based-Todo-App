---
id: "002"
title: "Create Add Task Specification"
stage: "spec"
date: "2025-12-31"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "add-task"
branch: "001-add-task"
user: "user"
command: "/sp.specify"
labels: ["specification","add-task","todo-app"]
links:
  spec: "specs/add-task/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - "specs/add-task/spec.md"
  - "specs/add-task/checklists/requirements.md"
tests:
  - "none"
---

## Prompt

/sp.specify add-task
Feature: Add a new task

User command: add <title> - desc:<description>

Examples:
- add Buy milk - desc:For breakfast
- add Call mom

Behavior:
- Extract title (everything before " - desc:")
- Extract description if provided, otherwise empty string
- Auto-generate incremental ID (starting from 1)
- Create Task with completed=False
- Add to TodoList
- Print confirmation: "Task <ID> added: <title>"

Constraints:
- Title cannot be empty (show error if missing)
- Use type hints everywhere
- Handle parsing robustly

## Response snapshot

Created feature specification at specs/add-task/spec.md with:
- 4 user stories (P1: add with desc, add without desc, error handling; P2: format variations)
- 12 functional requirements covering parsing, validation, task creation, output
- 6 measurable success criteria
- Assumptions documented (ID persistence, case-sensitive parsing, whitespace handling)
- Out of scope clearly defined (no modification, deletion, persistence)

Checklist validated: all items pass, no [NEEDS CLARIFICATION] markers.

## Outcome

- ✅ Impact: Feature specification complete and validated
- 🧪 Tests: none
- 📁 Files: 2 created (spec.md, checklists/requirements.md)
- 🔁 Next prompts: /sp.plan to create architecture plan
- 🧠 Reflection: Specification focused on user value, no implementation details leaked

## Evaluation notes (flywheel)

- Failure modes observed: "none"
- Graders run and results (PASS/FAIL): "none"
- Prompt variant (if applicable): "none"
- Next experiment (smallest change to try): "none"
