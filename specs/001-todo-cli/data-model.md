# Data Model: In-Memory Todo CLI

**Feature**: 001-todo-cli
**Date**: 2025-12-29
**Purpose**: Define the Task entity structure, validation rules, and state transitions

## Entity: Task

A Task represents a single todo item that a user wants to track.

### Attributes

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| `id` | `int` | Yes (auto-generated) | Sequential (starts at 1) | Positive integer, unique | Unique identifier for the task |
| `title` | `str` | Yes | N/A | 1-200 characters | Short description of what needs to be done |
| `description` | `str` | No | `""` (empty string) | 0-1000 characters | Optional detailed information about the task |
| `status` | `Literal["incomplete", "complete"]` | Yes | `"incomplete"` | Must be "incomplete" or "complete" | Current completion state of the task |

### Data Structure (Python Implementation)

```python
from dataclasses import dataclass
from typing import Literal

@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique identifier (auto-generated, sequential)
        title: Task description (1-200 characters, required)
        description: Detailed information (0-1000 characters, optional)
        status: Completion state ("incomplete" or "complete")
    """
    id: int
    title: str
    description: str = ""
    status: Literal["incomplete", "complete"] = "incomplete"

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if not 1 <= len(self.title) <= 200:
            raise ValueError(f"Title must be 1-200 characters, got {len(self.title)}")
        if len(self.description) > 1000:
            raise ValueError(f"Description must be 0-1000 characters, got {len(self.description)}")
        if self.status not in ("incomplete", "complete"):
            raise ValueError(f"Status must be 'incomplete' or 'complete', got '{self.status}'")
```

## Validation Rules

### Title Validation

**Rule**: Title must be between 1 and 200 characters (inclusive)

**Rationale**:
- Minimum 1 character ensures every task has a meaningful identifier
- Maximum 200 characters keeps titles concise and scannable in list view

**Error Handling**:
- Empty title (`""`) → Error: "Title cannot be empty"
- Title with only whitespace → Error: "Title cannot be only whitespace"
- Title exceeding 200 characters → Error: "Title must be 200 characters or less (got N characters)"

**Implementation Location**: `validators.py::validate_title()`

```python
def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate task title.

    Returns:
        (True, "") if valid
        (False, error_message) if invalid
    """
    if not title or not title.strip():
        return (False, "Title cannot be empty or only whitespace")
    if len(title) > 200:
        return (False, f"Title must be 200 characters or less (got {len(title)} characters)")
    return (True, "")
```

### Description Validation

**Rule**: Description must be 0-1000 characters (inclusive)

**Rationale**:
- Optional (0 characters allowed) for simple tasks
- Maximum 1000 characters prevents excessive detail while allowing meaningful context

**Error Handling**:
- Description exceeding 1000 characters → Error: "Description must be 1000 characters or less (got N characters)"
- Empty description (`""`) → Valid (default value)

**Implementation Location**: `validators.py::validate_description()`

```python
def validate_description(description: str) -> tuple[bool, str]:
    """
    Validate task description.

    Returns:
        (True, "") if valid
        (False, error_message) if invalid
    """
    if len(description) > 1000:
        return (False, f"Description must be 1000 characters or less (got {len(description)} characters)")
    return (True, "")
```

### ID Validation

**Rule**: Task ID must exist in the task store before update/delete/complete operations

**Rationale**: Prevents operations on non-existent tasks

**Error Handling**:
- ID not found → Error: "Task with ID N not found"
- Invalid ID format (non-integer) → Error: "Task ID must be a positive integer"

**Implementation Location**: `validators.py::validate_task_exists()`

```python
def validate_task_exists(task_id: int) -> tuple[bool, str]:
    """
    Validate that a task ID exists in storage.

    Returns:
        (True, "") if task exists
        (False, error_message) if task not found
    """
    from task_store import exists

    if not isinstance(task_id, int) or task_id < 1:
        return (False, "Task ID must be a positive integer")
    if not exists(task_id):
        return (False, f"Task with ID {task_id} not found")
    return (True, "")
```

### Status Validation

**Rule**: Status must be exactly "incomplete" or "complete"

**Rationale**: Two-state system is simple and sufficient for Phase-1 scope

**Error Handling**:
- Invalid status value → Error: "Status must be 'incomplete' or 'complete'"

**Implementation Location**: Built into Task dataclass `__post_init__` validation

## State Transitions

Tasks have two states with one transition:

```
[incomplete] <─────────> [complete]
   (default)    toggle     (user-set)
```

### State Diagram

```
┌─────────────┐
│  incomplete │ ◄─── Default state on task creation
└──────┬──────┘
       │
       │ complete command (task_id)
       │
       ▼
┌─────────────┐
│   complete  │
└──────┬──────┘
       │
       │ complete command (task_id) - TOGGLE back
       │
       ▼
┌─────────────┐
│  incomplete │
└─────────────┘
```

### Transition Rules

| Current State | Action | New State | Operation |
|---------------|--------|-----------|-----------|
| `incomplete` | `complete <id>` | `complete` | Mark task done |
| `complete` | `complete <id>` | `incomplete` | Mark task undone (toggle) |

**Note**: The `complete` command acts as a toggle - it flips the status regardless of current state.

### Implementation

```python
# task_manager.py::complete_task()
def complete_task(task_id: int) -> Task:
    """
    Toggle task completion status.

    Args:
        task_id: ID of task to toggle

    Returns:
        Updated task

    Raises:
        ValueError: If task ID not found
    """
    task = task_store.get(task_id)
    if task is None:
        raise ValueError(f"Task with ID {task_id} not found")

    # Toggle status
    new_status = "incomplete" if task.status == "complete" else "complete"
    task.status = new_status

    task_store.update(task_id, task)
    return task
```

## ID Generation Strategy

**Strategy**: Sequential integer IDs starting from 1

**Implementation**:
```python
# task_store.py
_next_id: int = 1

def _generate_id() -> int:
    """Generate next sequential task ID."""
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id
```

**Properties**:
- **Deterministic**: Same sequence of operations produces same IDs
- **Unique**: IDs never repeat within a session
- **Sequential**: IDs increment by 1 (1, 2, 3, ...)
- **User-friendly**: Small integers easy to type and remember
- **Persistent within session**: Counter maintained in memory
- **Reset on restart**: Counter resets to 1 when application exits (intentional for Phase-1)

**Rationale**:
- Simple to implement and understand
- No collision risk (sequential guarantees uniqueness)
- Deterministic (supports testing and reproducibility)
- User-friendly (small integers in CLI commands)

**Alternative Rejected**: UUIDs - Too complex for Phase-1, harder to type in CLI

## Entity Relationships

Phase-1 has a single entity (Task) with no relationships.

**Future Phases** may introduce:
- **User** → many **Tasks** (multi-user support)
- **Project** → many **Tasks** (task grouping)
- **Task** → many **Subtasks** (task decomposition)

These are EXPLICITLY OUT OF SCOPE for Phase-1.

## Storage Schema

**In-Memory Representation**:
```python
# task_store.py internal state
_tasks: dict[int, Task] = {}
_next_id: int = 1
```

**Example State**:
```python
{
    1: Task(id=1, title="Buy groceries", description="Milk, eggs, bread", status="incomplete"),
    2: Task(id=2, title="Write report", description="", status="complete"),
    3: Task(id=3, title="Call dentist", description="Schedule checkup", status="incomplete")
}
```

**Characteristics**:
- **Fast lookups**: O(1) access by ID
- **Fast insertions**: O(1) dict insert
- **Fast deletions**: O(1) dict pop
- **Listing**: O(n) iteration (n = number of tasks)
- **No persistence**: Data lost on application exit (intentional for Phase-1)

## Data Integrity Rules

### Rule 1: ID Uniqueness
- **Guarantee**: No two tasks have the same ID within a session
- **Enforcement**: Sequential ID generation (no manual ID assignment)

### Rule 2: Title Required
- **Guarantee**: Every task has a non-empty title
- **Enforcement**: Validation at creation and update (validators.py)

### Rule 3: Valid Status
- **Guarantee**: Task status is always "incomplete" or "complete"
- **Enforcement**: Type hints + dataclass validation + enum-like Literal type

### Rule 4: Bounded Lengths
- **Guarantee**: Title ≤200 chars, Description ≤1000 chars
- **Enforcement**: Validation at creation and update (validators.py)

### Rule 5: Referential Integrity
- **Guarantee**: Operations on task IDs only succeed if task exists
- **Enforcement**: validators.py::validate_task_exists() called before all ID-based operations

## Default Values

| Attribute | Default Value | When Applied |
|-----------|---------------|--------------|
| `id` | Auto-generated (sequential) | On task creation |
| `title` | N/A (required) | Must be provided by user |
| `description` | `""` (empty string) | If not provided by user |
| `status` | `"incomplete"` | On task creation |

## Example Task Lifecycle

```python
# 1. Task Creation
task1 = Task(id=1, title="Buy groceries")
# Result: Task(id=1, title="Buy groceries", description="", status="incomplete")

# 2. Task with Description
task2 = Task(id=2, title="Write report", description="Q4 summary")
# Result: Task(id=2, title="Write report", description="Q4 summary", status="incomplete")

# 3. Mark Complete
task1.status = "complete"
# Result: Task(id=1, title="Buy groceries", description="", status="complete")

# 4. Update Title
task2.title = "Write quarterly report"
# Result: Task(id=2, title="Write quarterly report", description="Q4 summary", status="incomplete")

# 5. Toggle Back to Incomplete
task1.status = "incomplete"
# Result: Task(id=1, title="Buy groceries", description="", status="incomplete")
```

## Validation Summary

| Validation | Location | Error Condition | Error Message |
|------------|----------|-----------------|---------------|
| Title length | validators.py | len(title) < 1 or len(title) > 200 | "Title must be 1-200 characters (got N)" |
| Title empty | validators.py | title == "" or title.isspace() | "Title cannot be empty or only whitespace" |
| Description length | validators.py | len(description) > 1000 | "Description must be 1000 characters or less (got N)" |
| Task exists | validators.py | task_id not in _tasks | "Task with ID N not found" |
| Valid ID | validators.py | not isinstance(id, int) or id < 1 | "Task ID must be a positive integer" |
| Valid status | Task.__post_init__ | status not in ["incomplete", "complete"] | "Status must be 'incomplete' or 'complete'" |

---

**Data Model Status**: ✅ COMPLETE
**Next Artifact**: contracts/ (command specifications)
