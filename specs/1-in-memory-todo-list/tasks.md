---
id: 9
title: Generate Tasks for To-Do List CLI
stage: tasks
date: 2026-01-13
surface: agent
model: gemini
feature: in-memory-todo-list
branch: 1-in-memory-todo-list
user: unknown
command: /sp.tasks
labels: [tasks, todo, cli, python]
links:
  spec: specs/1-in-memory-todo-list/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - .specify/templates/tasks-template.md
 - specs/1-in-memory-todo-list/tasks.md
 - specs/1-in-memory-todo-list/spec.md
 - specs/1-in-memory-todo-list/plan.md
tests:
 - none
---

## Prompt

---

description: "Task list template for feature implementation"
---

# Tasks: In-Memory To-Do List

**Input**: Design documents from `/specs/1-in-memory-todo-list/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: Tests are included as requested by the constitution (type hinting, robust input handling).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan (`src/cli`, `src/models`, `src/services`, `tests/`)
- [ ] T002 Initialize Python project with dependencies (`requirements.txt`)
- [ ] T003 [P] Configure linters (`ruff`, `flake8`) and formatters (`black`, `isort`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Configure static type checking (`mypy`)
- [ ] T005 Setup CLI argument parsing using `argparse`
- [ ] T006 Implement in-memory data structure (e.g., a list to hold `ToDoItem` objects in `src/models/todo_item.py` and managed by `src/services/todo_service.py`)
- [ ] T007 Implement basic error handling and logging infrastructure in `src/`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Manage To-Do Items (Priority: P1) 🎯 MVP

**Goal**: Implement core functionality to add, view, update, and delete to-do items.

**Independent Test**: A user can add a task, view it, update its text, and then delete it.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Unit tests for `ToDoItem` model in `tests/unit/models/test_todo_item.py`
- [ ] T009 [P] [US1] Unit tests for `ToDoService` (add, view, update, delete) in `tests/unit/services/test_todo_service.py`

### Implementation for User Story 1

- [ ] T010 [US1] Implement `add` command functionality and `argparse` integration in `src/cli/main.py`
- [ ] T011 [US1] Implement `add` core logic in `src/services/todo_service.py`
- [ ] T012 [US1] Implement `view` (single item) command functionality and `argparse` integration in `src/cli/main.py`
- [ ] T013 [US1] Implement `view` core logic in `src/services/todo_service.py`
- [ ] T014 [US1] Implement `update` command functionality (incl. input validation) and `argparse` integration in `src/cli/main.py`
- [ ] T015 [US1] Implement `update` core logic in `src/services/todo_service.py`
- [ ] T016 [US1] Implement `delete` command functionality and `argparse` integration in `src/cli/main.py`
- [ ] T017 [US1] Implement `delete` core logic in `src/services/todo_service.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Track Task Status (Priority: P1)

**Goal**: Implement functionality to mark to-do items as complete or incomplete.

**Independent Test**: A user can mark a task as complete and then mark it as incomplete.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T018 [P] [US2] Unit tests for status toggling in `tests/unit/services/test_todo_service.py`

### Implementation for User Story 2

- [ ] T019 [US2] Implement `complete` command functionality and `argparse` integration in `src/cli/main.py`
- [ ] T020 [US2] Implement `complete` core logic in `src/services/todo_service.py`
- [ ] T021 [US2] Implement `incomplete` command functionality and `argparse` integration in `src/cli/main.py`
- [ ] T022 [US2] Implement `incomplete` core logic in `src/services/todo_service.py`

**Checkpoint**: User Stories 1 and 2 should both work independently

---

## Phase 5: User Story 3 - View All To-Dos (Priority: P1)

**Goal**: Implement functionality to view all to-do items.

**Independent Test**: A user can add multiple tasks and then view them all.

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T023 [P] [US3] Unit tests for `view_all` functionality in `tests/unit/services/test_todo_service.py`

### Implementation for User Story 3

- [ ] T024 [US3] Ensure `view all` command functionality in `src/cli/main.py` handles displaying multiple items and an empty list gracefully.
- [ ] T025 [US3] Ensure `view all` core logic in `src/services/todo_service.py` returns all items correctly.

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and align with constitution.

- [ ] T026 [P] Add comprehensive type hints to all Python code (`src/` and `tests/`).
- [ ] T027 [P] Implement robust input validation for all CLI arguments (handle null/empty inputs gracefully) in `src/cli/main.py`.
- [ ] T028 Ensure CLI output is clean, professional, and scannable, adhering to Principle IV.
- [ ] T029 Add unit tests for error handling and edge cases in `tests/unit/`.
- [ ] T030 Add integration tests for end-to-end CLI command execution in `tests/integration/`.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (US1 -> US2 -> US3)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Depends on US1 for core item management, but should be independently testable.
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - Depends on US1 for core item management, but should be independently testable.

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before CLI commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- User stories can be worked on in parallel if team capacity allows, but P1 stories should be prioritized.
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch implementation tasks for User Story 1 (can be parallelized if independent):
Task: "Implement add command functionality and argparse integration in src/cli/main.py"
Task: "Implement add core logic in src/services/todo_service.py"

# Launch tests for User Story 1 (can be parallelized):
Task: "Unit tests for ToDoItem model in tests/unit/models/test_todo_item.py"
Task: "Unit tests for ToDoService (add, view, update, delete) in tests/unit/services/test_todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Manage To-Do Items)
4. Complete Phase 4: User Story 2 (Track Task Status)
5. **STOP and VALIDATE**: Test MVP functionality independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- State reset on exit will be implicitly handled by in-memory data structure; ensure no persistence is added.