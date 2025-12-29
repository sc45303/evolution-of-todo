---
id: 003
title: Todo CLI Implementation Plan
stage: plan
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-todo-cli
branch: 001-todo-cli
user: suhail
command: /sp.plan
labels: ["plan", "architecture", "phase-1", "todo-cli"]
links:
  spec: specs/001-todo-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-todo-cli/plan.md
  - specs/001-todo-cli/research.md
  - specs/001-todo-cli/data-model.md
  - specs/001-todo-cli/quickstart.md
  - specs/001-todo-cli/contracts/add.md
  - specs/001-todo-cli/contracts/list.md
  - specs/001-todo-cli/contracts/update.md
  - specs/001-todo-cli/contracts/delete.md
  - specs/001-todo-cli/contracts/complete.md
tests:
  - N/A (planning document, no tests)
---

## Prompt

Create an sp.plan markdown file for the project:

"Evolution of Todo – Phase I: In-Memory Python Todo CLI Application"

Follow the Spec-Kit Plus planning style.

Purpose:
Define the implementation plan for a spec-driven, in-memory Python Todo CLI
application generated entirely by Claude Code.

Create:
- High-level architecture overview
- Folder and project structure using UV
- Clear definition of a single application entry point
- Step-by-step implementation phases
- Validation and testing strategy

Architecture sketch:
- Modular Python CLI application
- Code may be split across multiple Python files based on responsibility
  (e.g., task logic, storage, validation, CLI handling)
- There must be exactly one execution entry point: main.py
- Running the application must only require executing main.py
- No other file may act as a runnable entry point

Project structure:
- Project must be initialized using UV
- Define the expected folder layout
- Include .claude directory, specs folder, and src folder
- src must contain multiple Python modules if needed
- src/main.py must be the only runnable file

Decisions needing documentation:
- Why a single entry point is enforced
- Why modular files are used internally
- Why in-memory storage is chosen for Phase-1
- Tradeoffs between simplicity, clarity, and future scalability

Testing and validation strategy:
- Manual CLI-based validation aligned with success criteria
- Validate each command: add, list, update, delete, complete
- Validate invalid input handling and edge cases
- Confirm that tasks do not persist after program exit
- Confirm application runs correctly only via main.py

Implementation approach:
- Spec-first workflow (no code before spec approval)
- Incremental generation: structure → logic → validation → output
- Continuous verification against sp.specify
- No manual coding at any stage

Constraints:
- No external libraries beyond standard Python
- No databases, files, or network access
- No AI, chatbot, or natural language features
- No features beyond Phase-1 scope

## Response snapshot

Created comprehensive implementation plan with architecture decisions, project structure, and Phase 0 + Phase 1 artifacts:

**plan.md** (368 lines):
- Technical Context: Python 3.13+, argparse, dict-based storage, manual validation
- Constitution Check: All 6 principles PASS
- Project Structure: Single CLI app, 5 Python modules (main, task_manager, task_store, validators, formatters)
- 5 Architecture Decisions documented with rationale, alternatives, trade-offs
- Implementation Phases: Phase 0 (research), Phase 1 (data model + contracts), Phase 2 (deferred to /sp.tasks)
- Validation Strategy: 17 acceptance scenarios, 7 edge cases, 7 success criteria
- Module Responsibilities: Clear separation of concerns (CLI, business logic, storage, validation, formatting)

**research.md** (5 decisions):
1. CLI Parsing: argparse (stdlib, robust, beginner-friendly)
2. Storage: dict[int, Task] (O(1) lookups, deterministic)
3. Modular Structure: 5 files by responsibility (maintainable, testable)
4. Single Entry Point: src/main.py (clarity, determinism)
5. Testing: Manual validation for Phase-1 (sufficient scope)

**data-model.md**:
- Task entity: id (int), title (1-200 chars), description (0-1000 chars), status (incomplete/complete)
- Validation rules: title length, description length, ID existence, status values
- State transitions: incomplete ↔ complete (toggle)
- ID generation: Sequential starting at 1
- Storage schema: dict[int, Task]

**contracts/** (5 command specifications):
- **add.md**: Create task with title + optional description
- **list.md**: Display all tasks with IDs, status, descriptions
- **update.md**: Modify title/description by ID
- **delete.md**: Remove task permanently by ID
- **complete.md**: Toggle completion status by ID

**quickstart.md**:
- Prerequisites (Python 3.13+)
- All 5 commands with syntax, examples, error handling
- Complete workflow example
- Common error messages
- Data persistence warning (in-memory only)
- Troubleshooting section

**Key Architectural Decisions**:
- Single entry point (main.py) for clarity and determinism
- 5 modular files balancing simplicity and maintainability
- Dict-based storage (O(1) performance, meets <1s goal)
- argparse for robust CLI (stdlib, automatic help)
- Manual validation (sufficient for 5-command MVP)

**Constitution Compliance**: All 6 principles validated ✅
- Spec-driven: Complete spec exists before plan
- AI-generated code: All code will be generated by Claude Code
- Phase isolation: No file I/O, databases, APIs
- CLI-only: argparse, stdout/stderr
- Simplicity: Clear separation of concerns, minimal abstraction
- Deterministic: Sequential IDs, predictable behavior

## Outcome

- ✅ Impact: Complete implementation plan ready for task generation; architecture fully specified with 5 decisions documented; all Phase 1 artifacts generated
- 🧪 Tests: N/A (planning artifacts) - 17 acceptance scenarios defined for implementation validation
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, contracts/add.md, contracts/list.md, contracts/update.md, contracts/delete.md, contracts/complete.md
- 🔁 Next prompts: Run /sp.tasks to generate executable task list organized by user story
- 🧠 Reflection: Plan successfully balances simplicity (Phase-1 scope) with clarity (5-module structure); all technical unknowns resolved; performance validated (dict storage provides 10-100x margin); constitution compliance verified; ready for implementation phase

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Constitution Check - all 6 principles PASS; Technical validation - all choices align with constraints
- Prompt variant (if applicable): Standard implementation planning following Spec-Kit Plus methodology
- Next experiment (smallest change to try): Test /sp.tasks command to generate tasks.md organized by user stories (P1→P4)
