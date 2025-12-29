# Command Contract: add

**Purpose**: Create a new task with a title and optional description

## Syntax

```bash
python src/main.py add <title> [--description <description>]
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `title` | string | Yes | N/A | Task description (1-200 characters) |
| `--description` | string | No | `""` | Detailed information (0-1000 characters) |

## Behavior

1. Validate title (1-200 characters, non-empty)
2. Validate description if provided (0-1000 characters)
3. Generate unique sequential ID
4. Create Task object with status="incomplete"
5. Store task in memory
6. Output success message with task ID

## Success Response

```
Task added successfully! (ID: N)
```

Where `N` is the auto-generated task ID.

## Error Responses

| Condition | Error Message | Exit Code |
|-----------|---------------|-----------|
| Empty title | `Error: Title cannot be empty` | 1 |
| Title too long (>200 chars) | `Error: Title must be 200 characters or less (got N characters)` | 1 |
| Description too long (>1000 chars) | `Error: Description must be 1000 characters or less (got N characters)` | 1 |
| Missing title argument | `Error: Title is required` | 1 |

## Examples

### Example 1: Add task with title only
```bash
$ python src/main.py add "Buy groceries"
Task added successfully! (ID: 1)
```

### Example 2: Add task with title and description
```bash
$ python src/main.py add "Write report" --description "Q4 summary for management"
Task added successfully! (ID: 2)
```

### Example 3: Error - empty title
```bash
$ python src/main.py add ""
Error: Title cannot be empty
```

### Example 4: Error - title too long
```bash
$ python src/main.py add "This is a very long title that exceeds the 200 character limit and will be rejected by the validation logic because it is simply too verbose and contains way too much information for a task title which should be concise and scannable at a glance"
Error: Title must be 200 characters or less (got 247 characters)
```

## Acceptance Criteria

From spec.md User Story 1:

1. ✅ **Given** the application is running, **When** I execute the add command with a title "Buy groceries", **Then** the task is created with a unique ID, the title "Buy groceries", no description, and incomplete status
2. ✅ **Given** the application is running, **When** I execute the add command with a title "Write report" and description "Q4 summary for management", **Then** the task is created with both title and description stored

## Implementation Notes

- Uses `argparse` for argument parsing
- Calls `task_manager.create_task(title, description)`
- Returns exit code 0 on success, 1 on error
- Errors written to stderr, success messages to stdout
