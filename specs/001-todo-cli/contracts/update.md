# Command Contract: update

**Purpose**: Modify the title or description of an existing task

## Syntax

```bash
python src/main.py update <id> [--title <new_title>] [--description <new_description>]
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `id` | integer | Yes | N/A | Task ID to update |
| `--title` | string | No | (unchanged) | New task title (1-200 characters) |
| `--description` | string | No | (unchanged) | New task description (0-1000 characters) |

**Note**: At least one of `--title` or `--description` must be provided.

## Behavior

1. Validate task ID exists
2. Validate at least one update parameter provided
3. Validate new title if provided (1-200 characters)
4. Validate new description if provided (0-1000 characters)
5. Retrieve task from storage
6. Update specified fields
7. Save updated task
8. Output success message

## Success Response

```
Task N updated successfully.
```

Where `N` is the task ID.

## Error Responses

| Condition | Error Message | Exit Code |
|-----------|---------------|-----------|
| Task ID not found | `Error: Task with ID N not found` | 1 |
| Invalid ID format | `Error: Task ID must be a positive integer` | 1 |
| No updates provided | `Error: At least one of --title or --description must be provided` | 1 |
| New title empty | `Error: Title cannot be empty` | 1 |
| New title too long (>200 chars) | `Error: Title must be 200 characters or less (got N characters)` | 1 |
| New description too long (>1000 chars) | `Error: Description must be 1000 characters or less (got N characters)` | 1 |

## Examples

### Example 1: Update title only
```bash
$ python src/main.py add "Buy milk"
Task added successfully! (ID: 1)
$ python src/main.py update 1 --title "Buy almond milk"
Task 1 updated successfully.
$ python src/main.py list
Tasks:
[1] [ ] Buy almond milk
```

### Example 2: Update description only
```bash
$ python src/main.py add "Prepare dinner"
Task added successfully! (ID: 2)
$ python src/main.py update 2 --description "For dinner party on Saturday"
Task 2 updated successfully.
$ python src/main.py list
Tasks:
[1] [ ] Buy almond milk
[2] [ ] Prepare dinner (For dinner party on Saturday)
```

### Example 3: Update both title and description
```bash
$ python src/main.py update 2 --title "Cook dinner" --description "Italian theme, 6 guests"
Task 2 updated successfully.
$ python src/main.py list
Tasks:
[1] [ ] Buy almond milk
[2] [ ] Cook dinner (Italian theme, 6 guests)
```

### Example 4: Error - task not found
```bash
$ python src/main.py update 999 --title "New title"
Error: Task with ID 999 not found
```

### Example 5: Error - no updates provided
```bash
$ python src/main.py update 1
Error: At least one of --title or --description must be provided
```

## Acceptance Criteria

From spec.md User Story 2:

1. ✅ **Given** a task with ID 1 exists with title "Buy milk", **When** I execute the update command to change the title to "Buy almond milk", **Then** the task title is updated and listing shows the new title
2. ✅ **Given** a task with ID 2 exists with no description, **When** I execute the update command to add description "For dinner party", **Then** the description is added to the task
3. ✅ **Given** a task with ID 3 exists, **When** I execute the update command with an invalid task ID, **Then** an error message is displayed indicating the task was not found
4. ✅ **Given** I attempt to update a task, **When** I provide neither a new title nor description, **Then** an error message indicates at least one field must be provided

## Implementation Notes

- Uses `argparse` for argument parsing with optional flags
- Calls `validators.validate_task_exists(id)` before proceeding
- Calls `task_manager.update_task(id, title=..., description=...)`
- Returns exit code 0 on success, 1 on error
- Errors written to stderr, success messages to stdout
- Task status is NOT modified by update command (use `complete` for that)
