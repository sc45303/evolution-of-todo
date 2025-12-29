# Command Contract: delete

**Purpose**: Remove a task from the system permanently

## Syntax

```bash
python src/main.py delete <id>
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `id` | integer | Yes | N/A | Task ID to delete |

## Behavior

1. Validate task ID exists
2. Retrieve task from storage
3. Remove task from storage
4. Output success message

**Warning**: Deletion is permanent. There is no undo in Phase-1.

## Success Response

```
Task N deleted successfully.
```

Where `N` is the deleted task ID.

## Error Responses

| Condition | Error Message | Exit Code |
|-----------|---------------|-----------|
| Task ID not found | `Error: Task with ID N not found` | 1 |
| Invalid ID format | `Error: Task ID must be a positive integer` | 1 |
| Missing ID argument | `Error: Task ID is required` | 1 |

## Examples

### Example 1: Delete existing task
```bash
$ python src/main.py add "Temporary task"
Task added successfully! (ID: 5)
$ python src/main.py list
Tasks:
[1] [ ] Buy groceries
[2] [ ] Write report
[5] [ ] Temporary task
$ python src/main.py delete 5
Task 5 deleted successfully.
$ python src/main.py list
Tasks:
[1] [ ] Buy groceries
[2] [ ] Write report
```

### Example 2: Error - task not found
```bash
$ python src/main.py delete 999
Error: Task with ID 999 not found
```

### Example 3: Error - missing ID
```bash
$ python src/main.py delete
Error: Task ID is required
```

### Example 4: Delete task then verify absence
```bash
$ python src/main.py add "Task A"
Task added successfully! (ID: 1)
$ python src/main.py add "Task B"
Task added successfully! (ID: 2)
$ python src/main.py add "Task C"
Task added successfully! (ID: 3)
$ python src/main.py delete 2
Task 2 deleted successfully.
$ python src/main.py list
Tasks:
[1] [ ] Task A
[3] [ ] Task C
```

**Note**: Task IDs are not reused - ID 2 will not be assigned to new tasks in this session.

## Acceptance Criteria

From spec.md User Story 4:

1. ✅ **Given** a task with ID 5 exists, **When** I execute the delete command with ID 5, **Then** the task is removed from the system
2. ✅ **Given** I have deleted task 5, **When** I list all tasks, **Then** task 5 does not appear in the list
3. ✅ **Given** I execute the delete command, **When** I provide an invalid task ID, **Then** an error message indicates the task was not found
4. ✅ **Given** I execute the delete command, **When** I provide no task ID, **Then** an error message indicates a task ID is required

## ID Reuse Behavior

**Phase-1 Behavior**: Task IDs are NEVER reused within a session.

**Example**:
```bash
$ python src/main.py add "Task 1"
Task added successfully! (ID: 1)
$ python src/main.py delete 1
Task 1 deleted successfully.
$ python src/main.py add "Task 2"
Task added successfully! (ID: 2)  # NOT ID 1
```

**Rationale**: Sequential ID generation prevents confusion and maintains predictability.

## Implementation Notes

- Uses `argparse` for argument parsing
- Calls `validators.validate_task_exists(id)` before proceeding
- Calls `task_manager.delete_task(id)`
- Returns exit code 0 on success, 1 on error
- Errors written to stderr, success messages to stdout
- Deletion is immediate and permanent (no confirmation prompt in Phase-1)
