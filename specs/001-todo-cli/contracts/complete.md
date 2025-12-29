# Command Contract: complete

**Purpose**: Toggle a task's completion status between incomplete and complete

## Syntax

```bash
python src/main.py complete <id>
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `id` | integer | Yes | N/A | Task ID to toggle completion status |

## Behavior

1. Validate task ID exists
2. Retrieve task from storage
3. Toggle status: `incomplete` → `complete` OR `complete` → `incomplete`
4. Save updated task
5. Output success message indicating new status

**Note**: This command acts as a toggle - it flips the status regardless of current state.

## Success Response

### When marking complete:
```
Task N marked as complete.
```

### When marking incomplete:
```
Task N marked as incomplete.
```

Where `N` is the task ID.

## Error Responses

| Condition | Error Message | Exit Code |
|-----------|---------------|-----------|
| Task ID not found | `Error: Task with ID N not found` | 1 |
| Invalid ID format | `Error: Task ID must be a positive integer` | 1 |
| Missing ID argument | `Error: Task ID is required` | 1 |

## Examples

### Example 1: Mark task as complete
```bash
$ python src/main.py add "Buy groceries"
Task added successfully! (ID: 1)
$ python src/main.py list
Tasks:
[1] [ ] Buy groceries
$ python src/main.py complete 1
Task 1 marked as complete.
$ python src/main.py list
Tasks:
[1] [✓] Buy groceries
```

### Example 2: Toggle back to incomplete
```bash
$ python src/main.py complete 1
Task 1 marked as incomplete.
$ python src/main.py list
Tasks:
[1] [ ] Buy groceries
```

### Example 3: Complete multiple tasks
```bash
$ python src/main.py add "Task A"
Task added successfully! (ID: 1)
$ python src/main.py add "Task B"
Task added successfully! (ID: 2)
$ python src/main.py add "Task C"
Task added successfully! (ID: 3)
$ python src/main.py complete 1
Task 1 marked as complete.
$ python src/main.py complete 3
Task 3 marked as complete.
$ python src/main.py list
Tasks:
[1] [✓] Task A
[2] [ ] Task B
[3] [✓] Task C
```

### Example 4: Error - task not found
```bash
$ python src/main.py complete 999
Error: Task with ID 999 not found
```

## Acceptance Criteria

From spec.md User Story 3:

1. ✅ **Given** a task with ID 1 exists and is incomplete, **When** I execute the complete command with ID 1, **Then** the task is marked as complete
2. ✅ **Given** a task with ID 2 exists and is complete, **When** I execute the complete command with ID 2 to toggle it back to incomplete, **Then** the task is marked as incomplete
3. ✅ **Given** I execute the complete command, **When** I provide an invalid task ID, **Then** an error message indicates the task was not found
4. ✅ **Given** I have marked task 3 as complete, **When** I list all tasks, **Then** task 3 is displayed with a clear completion indicator

## State Transition Behavior

```
Current Status  →  Action: complete <id>  →  New Status
─────────────────────────────────────────────────────────
incomplete      →  complete <id>           →  complete
complete        →  complete <id>           →  incomplete
```

**Key Point**: The command always toggles. There is no separate "uncomplete" or "incomplete" command.

## Display Indicators

| Status | List Display | Description |
|--------|--------------|-------------|
| `incomplete` | `[ ]` | Empty checkbox |
| `complete` | `[✓]` | Checked checkbox |

**Example List Output**:
```
Tasks:
[1] [✓] Completed task
[2] [ ] Incomplete task
```

## Implementation Notes

- Uses `argparse` for argument parsing
- Calls `validators.validate_task_exists(id)` before proceeding
- Calls `task_manager.complete_task(id)` which handles the toggle logic
- Returns exit code 0 on success, 1 on error
- Errors written to stderr, success messages to stdout
- Success message indicates the NEW status (not the action taken)

## Toggle Logic Implementation

```python
# task_manager.py::complete_task()
def complete_task(task_id: int) -> Task:
    task = task_store.get(task_id)
    if task is None:
        raise ValueError(f"Task with ID {task_id} not found")

    # Toggle status
    if task.status == "incomplete":
        task.status = "complete"
        message = f"Task {task_id} marked as complete."
    else:
        task.status = "incomplete"
        message = f"Task {task_id} marked as incomplete."

    task_store.update(task_id, task)
    return task, message
```

## Future Enhancements (Out of Scope for Phase-1)

- Separate `complete` and `uncomplete` commands
- Bulk complete multiple tasks
- Complete all tasks matching criteria
- Completion timestamp tracking
- Completion history or audit trail

These are EXPLICITLY OUT OF SCOPE for Phase-1.
