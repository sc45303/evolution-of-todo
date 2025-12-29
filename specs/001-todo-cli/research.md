# Research and Architecture Decisions: In-Memory Todo CLI

**Feature**: 001-todo-cli
**Date**: 2025-12-29
**Purpose**: Document technical research and architecture decisions for Phase-1 implementation

## Research Questions

Based on the Technical Context section in plan.md, the following unknowns required research:

1. Which Python CLI parsing library meets Phase-1 constraints?
2. What in-memory storage structure provides optimal performance?
3. Should the application use a single file or modular structure?
4. How should the single entry point requirement be implemented?
5. What testing approach is appropriate for Phase-1 scope?

## Decision 1: CLI Parsing Library

### Research Question
Which command-line parsing approach satisfies the requirements: beginner-friendly, robust error handling, standard library only, cross-platform?

### Options Evaluated

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| **argparse** (stdlib) | Built-in help generation, robust validation, no dependencies, cross-platform | Slightly verbose setup | ✅ **SELECTED** |
| Manual sys.argv parsing | Maximum control, minimal code | Error-prone, no built-in help, manual validation required | ❌ REJECTED |
| Click library | Clean API, powerful features | External dependency (FORBIDDEN by constitution) | ❌ REJECTED |
| Typer library | Modern, type-based | External dependency (FORBIDDEN by constitution) | ❌ REJECTED |

### Decision
**Use Python standard library `argparse` module**

### Rationale
- ✅ **Zero external dependencies** (meets constitution Principle III)
- ✅ **Automatic help generation** (`python src/main.py --help`)
- ✅ **Built-in error handling** for invalid arguments
- ✅ **Beginner-friendly** with clear error messages
- ✅ **Cross-platform** (Windows, macOS, Linux)
- ✅ **Well-documented** with extensive Python documentation
- ⚠️ Setup slightly verbose (acceptable trade-off for robustness)

### Implementation Notes
```python
import argparse

parser = argparse.ArgumentParser(description="In-Memory Todo CLI")
subparsers = parser.add_subparsers(dest='command', required=True)

# add command
add_parser = subparsers.add_parser('add', help='Add a new task')
add_parser.add_argument('title', help='Task title (1-200 characters)')
add_parser.add_argument('--description', default='', help='Optional task description')

# list command
list_parser = subparsers.add_parser('list', help='List all tasks')

# ... etc
```

## Decision 2: In-Memory Storage Structure

### Research Question
What Python data structure provides O(1) task retrieval by ID while maintaining sequential ID generation?

### Options Evaluated

| Option | Lookup Speed | ID Generation | Memory Usage | Verdict |
|--------|--------------|---------------|--------------|---------|
| **Dict[int, Task]** | O(1) | Sequential counter | Moderate | ✅ **SELECTED** |
| List[Task] | O(n) | Index-based | Efficient | ❌ REJECTED (slow lookup) |
| List[Task] with binary search | O(log n) | Sequential | Efficient | ❌ REJECTED (unnecessary complexity) |

### Decision
**Use `dict[int, Task]` with separate `_next_id` counter**

### Rationale
- ✅ **O(1) lookups by ID** (meets performance goal: <1s for 1000 tasks)
- ✅ **Sequential ID generation** via counter (deterministic)
- ✅ **Simple implementation** (aligns with Principle V: Simplicity)
- ✅ **Easy deletion** (dict.pop(id) is O(1))
- ⚠️ Slightly higher memory overhead vs list (acceptable for Phase-1 scale)

### Implementation Pattern
```python
# task_store.py
from dataclasses import dataclass
from typing import Dict

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str  # "complete" or "incomplete"

_tasks: Dict[int, Task] = {}
_next_id: int = 1

def add_task(title: str, description: str = "") -> int:
    global _next_id
    task_id = _next_id
    _tasks[task_id] = Task(task_id, title, description, "incomplete")
    _next_id += 1
    return task_id
```

### Performance Analysis
- **Add operation**: O(1) - dict insert
- **Retrieve by ID**: O(1) - dict lookup
- **List all**: O(n) - iterate dict values
- **Delete**: O(1) - dict pop
- **Update**: O(1) - dict access + attribute assignment

**Conclusion**: Dict-based storage meets all Phase-1 performance goals (<1s for 1000 tasks).

## Decision 3: Single File vs Modular Structure

### Research Question
Should the application be implemented as one monolithic file or multiple focused modules?

### Options Evaluated

| Option | Maintainability | Testability | Clarity | Verdict |
|--------|-----------------|-------------|---------|---------|
| **5 focused modules** | High (isolated changes) | High (test each module) | High (clear responsibilities) | ✅ **SELECTED** |
| Monolithic main.py | Low (all code in one file) | Medium (hard to isolate) | Low (mixed concerns) | ❌ REJECTED |
| 10+ granular modules | Medium (over-engineered) | High (but excessive) | Medium (too fragmented) | ❌ REJECTED |

### Decision
**Split into 5 Python modules by responsibility**

1. **main.py**: Entry point, CLI parsing, command routing
2. **task_manager.py**: Business logic (task lifecycle operations)
3. **task_store.py**: Data access layer (in-memory CRUD)
4. **validators.py**: Input validation (prevent invalid state)
5. **formatters.py**: Output formatting (consistent display)

### Rationale
- ✅ **Single Responsibility Principle** (each module has one clear purpose)
- ✅ **Maintainable** (changes to validation don't affect storage)
- ✅ **Testable** (each module independently verifiable)
- ✅ **Extensible** (future phases can swap modules, e.g., replace task_store with file-based version)
- ✅ **Beginner-friendly** (clear structure helps learning)
- ⚠️ 5 files instead of 1 (acceptable for maintainability gain)

### Module Dependency Graph
```
main.py
  ├─> task_manager.py
  │     ├─> task_store.py
  │     ├─> validators.py
  │     └─> formatters.py
  ├─> formatters.py
  └─> validators.py
```

**Note**: Acyclic dependencies maintain simplicity.

## Decision 4: Single Entry Point Implementation

### Research Question
How should the "single entry point" requirement be enforced while allowing modular internal structure?

### Options Evaluated

| Option | Enforceability | Clarity | Verdict |
|--------|----------------|---------|---------|
| **main.py as sole executable** | High (documented in quickstart) | High (one obvious way) | ✅ **SELECTED** |
| Multiple entry points (add.py, list.py, etc.) | Low (confusing for users) | Low (which file to run?) | ❌ REJECTED |
| Package execution (`python -m todo`) | Medium (requires __main__.py) | Medium (less obvious) | ❌ REJECTED |

### Decision
**Use `src/main.py` as the sole runnable file**

### Enforcement Strategy
1. **Documentation**: quickstart.md clearly states `python src/main.py <command>`
2. **Module Structure**: Other files (task_manager, task_store, etc.) are libraries, not scripts
3. **No `if __name__ == "__main__"` blocks** in non-main.py files
4. **README clarity**: Single entry point emphasized in project overview

### Rationale
- ✅ **Beginner-friendly**: Eliminates confusion about which file to execute
- ✅ **Deterministic**: One and only one way to run the application
- ✅ **Educational**: Demonstrates proper Python application structure
- ✅ **Testable**: Single integration point simplifies validation

### Implementation Example
```bash
# Correct (documented in quickstart.md)
python src/main.py add "Buy groceries"
python src/main.py list
python src/main.py update 1 --title "Buy milk"

# Incorrect (not supported)
python src/task_manager.py  # This file is a library, not an entry point
python src/add.py           # This file does not exist
```

## Decision 5: Testing Approach for Phase-1

### Research Question
Should Phase-1 include automated testing infrastructure, or rely on manual validation?

### Options Evaluated

| Option | Complexity | Coverage | Constitution Alignment | Verdict |
|--------|------------|----------|------------------------|---------|
| **Manual CLI validation** | Low (no test infrastructure) | Sufficient (17 scenarios) | Aligned (tests optional) | ✅ **SELECTED** |
| pytest test suite | High (test setup required) | High (automated coverage) | Premature for Phase-1 | ❌ DEFERRED |
| Inline doctest | Medium (embedded in code) | Low (limited scope) | Insufficient validation | ❌ REJECTED |

### Decision
**Use manual CLI validation against acceptance scenarios**

### Validation Process
1. **Execute all 17 acceptance scenarios** from spec.md manually
2. **Test each edge case** (7 identified in spec.md)
3. **Verify success criteria** (7 measurable outcomes)
4. **Confirm deterministic behavior** (identical inputs → identical outputs)

### Rationale
- ✅ **Sufficient for Phase-1 scope** (5 commands, 17 scenarios manageable)
- ✅ **No added complexity** (focus on core functionality)
- ✅ **Constitution-aligned** ("pytest if tests are implemented" → deferred to Phase-2)
- ✅ **Manual validation appropriate** for educational demonstration
- ⚠️ Manual effort required (acceptable for MVP validation)

### Future Testing Strategy (Phase-2+)
When automated testing is requested:
- Add pytest to dependencies
- Create tests/unit/, tests/integration/, tests/contract/ directories
- Write tests for each module (task_store, validators, task_manager, formatters)
- Add CI/CD integration (GitHub Actions, etc.)

## Technology Stack Summary

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| **Language** | Python 3.13+ | Constitution requirement |
| **CLI Parsing** | argparse (stdlib) | No external deps, robust, beginner-friendly |
| **Storage** | dict[int, Task] | O(1) lookups, simple, deterministic |
| **Type Hints** | typing, dataclasses (stdlib) | Clear contracts, no runtime overhead |
| **Entry Point** | src/main.py | Single obvious way to run application |
| **Module Count** | 5 files | Balanced clarity vs simplicity |
| **Testing** | Manual validation | Sufficient for Phase-1 scope |
| **Dependencies** | None (stdlib only) | Constitution Principle III compliance |

## Performance Validation

### Expected Performance (based on dict-based storage)
- **Add task**: <1ms (single dict insert)
- **List 100 tasks**: <10ms (iterate 100 items)
- **List 1000 tasks**: <100ms (iterate 1000 items)
- **Update task**: <1ms (dict lookup + assignment)
- **Delete task**: <1ms (dict pop)
- **Complete task**: <1ms (dict lookup + assignment)

### Success Criteria Mapping
- **SC-001**: Add + list <3s → Expected: <100ms ✅
- **SC-002**: List 100 tasks <1s → Expected: <10ms ✅
- **SC-003**: All ops with 1000 tasks <1s → Expected: <100ms per op ✅

**Conclusion**: Dict-based storage provides 10-100x performance margin beyond requirements.

## Risk Mitigation

### Risk: Python 3.13 Adoption
**Mitigation**: No Python 3.13-specific features used. Can downgrade to 3.11+ if needed.

### Risk: Manual Testing Coverage
**Mitigation**: Comprehensive edge case list (7 cases) + 17 acceptance scenarios provide thorough coverage.

### Risk: Over-Engineering
**Mitigation**: Constitution Principle V (Simplicity) enforces minimal abstraction. Regular spec validation prevents scope creep.

## References

- Python argparse documentation: https://docs.python.org/3/library/argparse.html
- Python dataclasses documentation: https://docs.python.org/3/library/dataclasses.html
- Constitution v1.0.0: `.specify/memory/constitution.md`
- Feature Specification: `specs/001-todo-cli/spec.md`
- Implementation Plan: `specs/001-todo-cli/plan.md`

---

**Research Status**: ✅ COMPLETE
**All Technical Unknowns Resolved**: Yes
**Ready for Phase 1 (Data Model & Contracts)**: Yes
