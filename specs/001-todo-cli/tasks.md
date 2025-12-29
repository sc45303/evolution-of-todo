---
description: "Task list for In-Memory Todo CLI Application"
---

# Tasks: In-Memory Todo CLI Application

**Input**: Design documents from `/specs/001-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not requested in specification - manual CLI validation will be performed

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- Paths shown below use single project structure per plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Initialize UV project with Python 3.13+ in phase-1/
- [X] T002 Create src/ directory for application modules
- [X] T003 [P] Create empty pyproject.toml with Python 3.13 requirement

**Checkpoint**: Project structure ready for module implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Define Task dataclass in src/task_store.py with id, title, description, status fields
- [X] T005 [P] Implement in-memory storage dict and ID counter in src/task_store.py
- [X] T006 [P] Implement add() function in src/task_store.py for creating tasks
- [X] T007 [P] Implement get() function in src/task_store.py for retrieving tasks by ID
- [X] T008 [P] Implement list_all() function in src/task_store.py for retrieving all tasks
- [X] T009 [P] Implement update() function in src/task_store.py for modifying tasks
- [X] T010 [P] Implement delete() function in src/task_store.py for removing tasks
- [X] T011 [P] Implement exists() function in src/task_store.py for ID validation
- [X] T012 [P] Implement validate_title() in src/validators.py for title length validation
- [X] T013 [P] Implement validate_description() in src/validators.py for description length validation
- [X] T014 [P] Implement validate_task_exists() in src/validators.py for ID existence checks
- [X] T015 [P] Implement format_task() in src/formatters.py for single task display
- [X] T016 [P] Implement format_task_list() in src/formatters.py for task list display
- [X] T017 [P] Implement format_error() in src/formatters.py for error message formatting
- [X] T018 [P] Implement format_success() in src/formatters.py for success message formatting

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and List Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with titles/descriptions and view all tasks in a formatted list

**Independent Test**: Add multiple tasks with different titles and descriptions, then list them to verify all tasks appear with correct information and status indicators

### Implementation for User Story 1

- [X] T019 [P] [US1] Implement create_task() in src/task_manager.py calling validators and task_store.add()
- [X] T020 [P] [US1] Implement get_all_tasks() in src/task_manager.py calling task_store.list_all()
- [X] T021 [US1] Create argparse parser in src/main.py with 'add' and 'list' subcommands
- [X] T022 [US1] Implement handle_add() in src/main.py calling task_manager.create_task() and formatters
- [X] T023 [US1] Implement handle_list() in src/main.py calling task_manager.get_all_tasks() and formatters
- [X] T024 [US1] Add main() function in src/main.py with error handling and sys.exit codes
- [X] T025 [US1] Add if __name__ == "__main__" block in src/main.py calling main()

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

**Manual Validation for US1**:
1. Run `python src/main.py add "Buy groceries"` → Verify task created with ID 1
2. Run `python src/main.py add "Write report" --description "Q4 summary"` → Verify task created with ID 2
3. Run `python src/main.py list` → Verify both tasks displayed with IDs and status
4. Run `python src/main.py list` on fresh start → Verify "No tasks found" message
5. Add tasks and verify incomplete tasks show `[ ]` indicator

---

## Phase 4: User Story 2 - Update Task Information (Priority: P2)

**Goal**: Enable users to modify the title or description of existing tasks

**Independent Test**: Create a task, update its title, update its description, then list to verify changes persisted correctly

### Implementation for User Story 2

- [ ] T026 [US2] Implement update_task() in src/task_manager.py with optional title/description parameters
- [ ] T027 [US2] Add 'update' subcommand to argparse parser in src/main.py
- [ ] T028 [US2] Implement handle_update() in src/main.py calling task_manager.update_task() and validators
- [ ] T029 [US2] Add validation for "at least one field required" in handle_update() in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

**Manual Validation for US2**:
1. Add task "Buy milk" → Update title to "Buy almond milk" → Verify change in list
2. Add task without description → Update description to "For dinner party" → Verify added
3. Try update with invalid ID → Verify error "Task with ID N not found"
4. Try update with no fields → Verify error "At least one field must be provided"

---

## Phase 5: User Story 3 - Mark Tasks Complete (Priority: P3)

**Goal**: Enable users to toggle task completion status for progress tracking

**Independent Test**: Create tasks, mark them complete, list to verify status change, then mark them incomplete again

### Implementation for User Story 3

- [ ] T030 [US3] Implement complete_task() in src/task_manager.py toggling status between incomplete/complete
- [ ] T031 [US3] Add 'complete' subcommand to argparse parser in src/main.py
- [ ] T032 [US3] Implement handle_complete() in src/main.py calling task_manager.complete_task()
- [ ] T033 [US3] Update format_task() in src/formatters.py to show [✓] for complete tasks

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

**Manual Validation for US3**:
1. Add task → Mark complete with ID → Verify status changes to complete
2. Mark complete task again → Verify toggles back to incomplete
3. Try complete with invalid ID → Verify error "Task with ID N not found"
4. List tasks → Verify complete tasks show [✓] indicator

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Enable users to remove unwanted tasks permanently

**Independent Test**: Create multiple tasks, delete specific ones by ID, then list to verify they no longer appear

### Implementation for User Story 4

- [ ] T034 [US4] Implement delete_task() in src/task_manager.py calling task_store.delete()
- [ ] T035 [US4] Add 'delete' subcommand to argparse parser in src/main.py
- [ ] T036 [US4] Implement handle_delete() in src/main.py calling task_manager.delete_task()

**Checkpoint**: All user stories should now be independently functional

**Manual Validation for US4**:
1. Add task with ID 5 → Delete ID 5 → Verify removed from list
2. Delete task → List tasks → Verify task absent
3. Try delete with invalid ID → Verify error "Task with ID N not found"
4. Try delete without ID → Verify error "Task ID is required"

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T037 [P] Add docstrings to all public functions in src/task_manager.py
- [ ] T038 [P] Add docstrings to all public functions in src/task_store.py
- [ ] T039 [P] Add docstrings to all validation functions in src/validators.py
- [ ] T040 [P] Add docstrings to all formatter functions in src/formatters.py
- [ ] T041 [P] Add module-level docstrings to all src/*.py files
- [ ] T042 Verify main.py help text is clear and accurate (`python src/main.py --help`)
- [ ] T043 Run edge case validation (empty title, title >200 chars, description >1000 chars)
- [ ] T044 Run performance validation (add 100 tasks, verify list <1s)
- [ ] T045 Verify tasks are lost after program exit (in-memory requirement)
- [ ] T046 Verify application runs correctly only via src/main.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories (uses existing add/list)
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories (uses existing add/list)
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories (uses existing add/list)

### Within Each User Story

- Foundational tasks (T004-T018) can run in parallel - all marked [P]
- Within US1: T019-T020 parallel, then T021-T025 sequential (main.py assembly)
- Within US2: T026 → T027 → T028 → T029 sequential
- Within US3: T030 → T031 → T032 → T033 sequential
- Within US4: T034 → T035 → T036 sequential
- Polish tasks (T037-T041) can run in parallel

### Parallel Opportunities

- **Setup tasks**: T001-T003 can run in parallel (T003 marked [P])
- **All Foundational tasks**: T004-T018 can run in parallel (all different files, no dependencies)
- **Once Foundational completes**: All user stories (US1, US2, US3, US4) can start in parallel
- **Polish tasks**: T037-T041 can run in parallel (different files, adding docstrings)

---

## Parallel Example: Foundational Phase

```bash
# Launch all foundational tasks together (all different files):
Task T004: Define Task dataclass in src/task_store.py
Task T005: Implement storage dict in src/task_store.py
Task T006: Implement add() in src/task_store.py
Task T007: Implement get() in src/task_store.py
Task T008: Implement list_all() in src/task_store.py
Task T009: Implement update() in src/task_store.py
Task T010: Implement delete() in src/task_store.py
Task T011: Implement exists() in src/task_store.py
Task T012: Implement validate_title() in src/validators.py
Task T013: Implement validate_description() in src/validators.py
Task T014: Implement validate_task_exists() in src/validators.py
Task T015: Implement format_task() in src/formatters.py
Task T016: Implement format_task_list() in src/formatters.py
Task T017: Implement format_error() in src/formatters.py
Task T018: Implement format_success() in src/formatters.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (add and list commands)
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Add tasks with various titles and descriptions
   - List tasks and verify display format
   - Verify empty list message
   - Verify status indicators
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (T019-T025)
   - Developer B: User Story 2 (T026-T029)
   - Developer C: User Story 3 (T030-T033)
   - Developer D: User Story 4 (T034-T036)
3. Stories complete and integrate independently

---

## Manual Validation Checklist

### User Story 1 (P1) - Add and List

- [ ] Add task with title only → Verify ID, title, incomplete status
- [ ] Add task with title and description → Verify both stored
- [ ] List 3 tasks → Verify all displayed with IDs and status
- [ ] List when empty → Verify "No tasks found" message
- [ ] List tasks → Verify incomplete shows [ ], complete shows [✓]

### User Story 2 (P2) - Update

- [ ] Update task title → Verify new title in list
- [ ] Update task description → Verify new description stored
- [ ] Update invalid ID → Verify error message
- [ ] Update with no changes → Verify error message

### User Story 3 (P3) - Complete

- [ ] Mark incomplete task complete → Verify status change
- [ ] Mark complete task incomplete (toggle) → Verify status change
- [ ] Complete invalid ID → Verify error message
- [ ] List after completing → Verify [✓] indicator shown

### User Story 4 (P4) - Delete

- [ ] Delete task by ID → Verify removed from list
- [ ] List after delete → Verify task absent
- [ ] Delete invalid ID → Verify error message
- [ ] Delete without ID → Verify error message

### Edge Cases

- [ ] Empty title → Verify error
- [ ] Title >200 chars → Verify error
- [ ] Description >1000 chars → Verify error
- [ ] 1000+ tasks → Verify list performance <1s
- [ ] Invalid command syntax → Verify helpful error

### Phase-1 Requirements

- [ ] Tasks stored in memory only (no files created)
- [ ] Tasks lost after application exit
- [ ] Application runs correctly via `python src/main.py <command>`
- [ ] No other entry points work (only main.py)
- [ ] All commands use argparse for parsing
- [ ] Errors go to stderr, output to stdout

---

## Notes

- [P] tasks = different files, no dependencies - can run in parallel
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Count Summary

- **Phase 1 (Setup)**: 3 tasks
- **Phase 2 (Foundational)**: 15 tasks (all parallelizable)
- **Phase 3 (US1)**: 7 tasks
- **Phase 4 (US2)**: 4 tasks
- **Phase 5 (US3)**: 4 tasks
- **Phase 6 (US4)**: 3 tasks
- **Phase 7 (Polish)**: 10 tasks

**Total**: 46 tasks

**Parallel Opportunities**: 19 tasks marked [P] can run in parallel

**MVP Scope**: Phases 1-3 only (25 tasks) delivers User Story 1 (add and list functionality)
