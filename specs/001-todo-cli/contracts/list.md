# Command Contract: list

**Purpose**: Display all tasks with their IDs, titles, and completion status

## Syntax

```bash
python src/main.py list
```

## Parameters

None

## Behavior

1. Retrieve all tasks from storage
2. Sort tasks by ID (ascending)
3. Format each task for display
4. Output formatted task list to stdout
5. If no tasks exist, display "No tasks found"

## Success Response

### When tasks exist:
```
Tasks:
[1] [ ] Buy groceries
[2] [✓] Write report
[3] [ ] Call dentist (Schedule checkup)
```

**Format Explanation**:
- `[ID]` - Task ID in square brackets
- `[ ]` - Incomplete status (empty checkbox)
- `[✓]` - Complete status (checked checkbox)
- Task title displayed after status
- Description shown in parentheses if non-empty

### When no tasks exist:
```
No tasks found.
```

## Error Responses

None - `list` command always succeeds (returns empty list if no tasks)

## Examples

### Example 1: List with multiple tasks
```bash
$ python src/main.py add "Buy groceries"
Task added successfully! (ID: 1)
$ python src/main.py add "Write report" --description "Q4 summary"
Task added successfully! (ID: 2)
$ python src/main.py complete 2
Task 2 marked as complete.
$ python src/main.py list
Tasks:
[1] [ ] Buy groceries
[2] [✓] Write report (Q4 summary)
```

### Example 2: List with no tasks
```bash
$ python src/main.py list
No tasks found.
```

### Example 3: List after adding three tasks
```bash
$ python src/main.py add "Task A"
Task added successfully! (ID: 1)
$ python src/main.py add "Task B"
Task added successfully! (ID: 2)
$ python src/main.py add "Task C"
Task added successfully! (ID: 3)
$ python src/main.py list
Tasks:
[1] [ ] Task A
[2] [ ] Task B
[3] [ ] Task C
```

## Acceptance Criteria

From spec.md User Story 1:

3. ✅ **Given** I have added three tasks, **When** I execute the list command, **Then** all three tasks are displayed with their IDs, titles, and completion status clearly indicated
4. ✅ **Given** I have no tasks, **When** I execute the list command, **Then** a message indicating no tasks exist is displayed
5. ✅ **Given** I have added tasks, **When** I list them, **Then** incomplete tasks are visually distinguished from complete tasks

## Display Format Specification

**Task Entry Format**:
```
[{id}] [{status_icon}] {title}[ ({description})]
```

**Components**:
- `{id}`: Integer task ID
- `{status_icon}`: `" "` for incomplete, `"✓"` for complete
- `{title}`: Task title
- `{description}`: Optional, shown in parentheses if non-empty

**Sorting**: Tasks displayed in ascending ID order (1, 2, 3, ...)

**Empty List Message**: `"No tasks found."`

## Implementation Notes

- Uses `task_manager.get_all_tasks()` to retrieve tasks
- Sorts by ID using `sorted(tasks, key=lambda t: t.id)`
- Calls `formatters.format_task_list(tasks)` for output generation
- Returns exit code 0 (always succeeds)
- Output written to stdout
