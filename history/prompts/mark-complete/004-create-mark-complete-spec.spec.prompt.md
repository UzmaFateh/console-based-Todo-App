---
id: "004"
title: "Create Mark Complete Specification"
stage: "spec"
date: "2025-12-31"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "mark-complete"
branch: "001-mark-complete"
user: "user"
command: "/sp.specify"
labels: ["specification","mark-complete","todo-app"]
links:
  spec: "specs/mark-complete/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - "specs/mark-complete/spec.md"
  - "specs/mark-complete/checklists/requirements.md"
tests:
  - "none"
---

## Prompt

/sp.specify mark-complete
Feature: Mark task as complete/incomplete

User command: complete <ID> or toggle <ID>

Behavior:
- Find task by ID
- Toggle completed status
- Print: "Task <ID> marked as complete" or "Task <ID> marked as incomplete"
- Error if ID not found

## Response snapshot

Created feature specification at specs/mark-complete/spec.md with:
- 4 user stories (P1: mark complete, mark incomplete, error on invalid ID; P2: alternate command)
- 10 functional requirements covering both commands, toggle behavior, error handling, input validation
- 6 measurable success criteria
- Assumptions documented (command equivalence, error message format, positive integers)
- Out of scope clearly defined (no bulk operations, undo, filtering)

Checklist validated: all items pass, no [NEEDS CLARIFICATION] markers.

## Outcome

- ✅ Impact: Feature specification complete and validated
- 🧪 Tests: none
- 📁 Files: 2 created (spec.md, checklists/requirements.md)
- 🔁 Next prompts: /sp.plan to create architecture plan
- 🧠 Reflection: Specification focused on user value, clear toggle behavior defined

## Evaluation notes (flywheel)

- Failure modes observed: "none"
- Graders run and results (PASS/FAIL): "none"
- Prompt variant (if applicable): "none"
- Next experiment (smallest change to try): "none"
