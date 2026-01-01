---
id: "005"
title: "Create Update Task Specification"
stage: "spec"
date: "2025-12-31"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "update-task"
branch: "001-update-task"
user: "user"
command: "/sp.specify"
labels: ["specification","update-task","todo-app"]
links:
  spec: "specs/update-task/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - "specs/update-task/spec.md"
  - "specs/update-task/checklists/requirements.md"
tests:
  - "none"
---

## Prompt

/sp.specify update-task
Feature: Update task title or description

User command: update <ID> <new title> - desc:<new description>

Example:
- update 1 Buy groceries - desc:Milk, eggs, bread

Behavior:
- Update title and/or description if provided
- Keep existing values if not provided in command
- Print confirmation
- Error if ID not found or title empty

## Response snapshot

Created feature specification at specs/update-task/spec.md with:
- 5 user stories (P1: update both, title only, errors for empty title and invalid ID; P2: partial description update)
- 13 functional requirements covering parsing, validation, update behavior, error handling
- 7 measurable success criteria
- Assumptions documented (command format, error messages, description preservation)
- Out of scope clearly defined (no status update, no batch operations)

Checklist validated: all items pass, no [NEEDS CLARIFICATION] markers.

## Outcome

- ✅ Impact: Feature specification complete and validated
- 🧪 Tests: none
- 📁 Files: 2 created (spec.md, checklists/requirements.md)
- 🔁 Next prompts: /sp.plan to create architecture plan
- 🧠 Reflection: Specification focused on user value, clear partial update behavior defined

## Evaluation notes (flywheel)

- Failure modes observed: "none"
- Graders run and results (PASS/FAIL): "none"
- Prompt variant (if applicable): "none"
- Next experiment (smallest change to try): "none"
