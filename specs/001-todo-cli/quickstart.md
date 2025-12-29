# Quickstart Guide: In-Memory Todo CLI

**Version**: Phase-1 (In-Memory)
**Last Updated**: 2025-12-29

## Prerequisites

- Python 3.13 or higher
- Terminal/Command Prompt access
- No external dependencies required (Python standard library only)

## Installation

1. **Clone or download the repository**:
   ```bash
   cd path/to/evolution-of-todo/phase-1
   ```

2. **Verify Python version**:
   ```bash
   python --version
   # Should output: Python 3.13.x or higher
   ```

3. **No installation required** - The application uses only Python standard library

## Running the Application

All commands are executed through the single entry point: `src/main.py`

**General Syntax**:
```bash
python src/main.py <command> [arguments] [options]
```

**Get Help**:
```bash
python src/main.py --help
python src/main.py <command> --help
```

## Basic Commands

### 1. Add a Task

Create a new task with a title and optional description.

**Syntax**:
```bash
python src/main.py add "<title>" [--description "<description>"]
```

**Examples**:
```bash
# Add a simple task
python src/main.py add "Buy groceries"
# Output: Task added successfully! (ID: 1)

# Add a task with description
python src/main.py add "Write report" --description "Q4 summary for management"
# Output: Task added successfully! (ID: 2)

# Add a task with multi-word title
python src/main.py add "Call dentist to schedule checkup"
# Output: Task added successfully! (ID: 3)
```

**Constraints**:
- Title: 1-200 characters (required)
- Description: 0-1000 characters (optional)

---

### 2. List All Tasks

Display all tasks with their IDs, titles, completion status, and descriptions (if any).

**Syntax**:
```bash
python src/main.py list
```

**Example**:
```bash
python src/main.py list
# Output:
# Tasks:
# [1] [ ] Buy groceries
# [2] [ ] Write report (Q4 summary for management)
# [3] [ ] Call dentist to schedule checkup
```

**Output Format**:
- `[ID]` - Task ID
- `[ ]` - Incomplete task (empty checkbox)
- `[✓]` - Complete task (checked checkbox)
- Title shown after status
- Description shown in parentheses if present

**When No Tasks Exist**:
```bash
python src/main.py list
# Output: No tasks found.
```

---

### 3. Update a Task

Modify the title or description of an existing task.

**Syntax**:
```bash
python src/main.py update <id> [--title "<new_title>"] [--description "<new_description>"]
```

**Examples**:
```bash
# Update title only
python src/main.py update 1 --title "Buy almond milk"
# Output: Task 1 updated successfully.

# Update description only
python src/main.py update 2 --description "Include Q4 metrics and forecasts"
# Output: Task 2 updated successfully.

# Update both title and description
python src/main.py update 3 --title "Schedule dentist appointment" --description "Prefer morning slots"
# Output: Task 3 updated successfully.
```

**Requirements**:
- Task ID must exist
- At least one of `--title` or `--description` must be provided

---

### 4. Mark Task Complete/Incomplete

Toggle a task's completion status.

**Syntax**:
```bash
python src/main.py complete <id>
```

**Examples**:
```bash
# Mark task as complete
python src/main.py complete 1
# Output: Task 1 marked as complete.

python src/main.py list
# Output:
# Tasks:
# [1] [✓] Buy almond milk
# [2] [ ] Write report (Include Q4 metrics and forecasts)
# [3] [ ] Schedule dentist appointment (Prefer morning slots)

# Toggle back to incomplete
python src/main.py complete 1
# Output: Task 1 marked as incomplete.

python src/main.py list
# Output:
# Tasks:
# [1] [ ] Buy almond milk
# [2] [ ] Write report (Include Q4 metrics and forecasts)
# [3] [ ] Schedule dentist appointment (Prefer morning slots)
```

**Behavior**:
- Command acts as a toggle
- `incomplete` → `complete`
- `complete` → `incomplete`

---

### 5. Delete a Task

Permanently remove a task from the system.

**Syntax**:
```bash
python src/main.py delete <id>
```

**Examples**:
```bash
# Delete a task
python src/main.py delete 2
# Output: Task 2 deleted successfully.

python src/main.py list
# Output:
# Tasks:
# [1] [ ] Buy almond milk
# [3] [ ] Schedule dentist appointment (Prefer morning slots)
```

**Warning**:
- Deletion is permanent (no undo in Phase-1)
- Task IDs are never reused within a session

---

## Complete Workflow Example

```bash
# Start with empty task list
python src/main.py list
# Output: No tasks found.

# Add some tasks
python src/main.py add "Buy groceries"
# Output: Task added successfully! (ID: 1)

python src/main.py add "Write blog post" --description "About Python CLI development"
# Output: Task added successfully! (ID: 2)

python src/main.py add "Review pull requests"
# Output: Task added successfully! (ID: 3)

# View all tasks
python src/main.py list
# Output:
# Tasks:
# [1] [ ] Buy groceries
# [2] [ ] Write blog post (About Python CLI development)
# [3] [ ] Review pull requests

# Complete a task
python src/main.py complete 1
# Output: Task 1 marked as complete.

# Update a task
python src/main.py update 2 --title "Write tutorial blog post"
# Output: Task 2 updated successfully.

# View updated list
python src/main.py list
# Output:
# Tasks:
# [1] [✓] Buy groceries
# [2] [ ] Write tutorial blog post (About Python CLI development)
# [3] [ ] Review pull requests

# Delete a task
python src/main.py delete 3
# Output: Task 3 deleted successfully.

# Final list
python src/main.py list
# Output:
# Tasks:
# [1] [✓] Buy groceries
# [2] [ ] Write tutorial blog post (About Python CLI development)
```

## Common Error Messages

### Empty Title
```bash
python src/main.py add ""
# Error: Title cannot be empty
```

### Title Too Long
```bash
python src/main.py add "This is a very long title that exceeds 200 characters..."
# Error: Title must be 200 characters or less (got 247 characters)
```

### Task Not Found
```bash
python src/main.py update 999 --title "New title"
# Error: Task with ID 999 not found
```

### No Update Provided
```bash
python src/main.py update 1
# Error: At least one of --title or --description must be provided
```

### Missing Required Argument
```bash
python src/main.py delete
# Error: Task ID is required
```

## Important Notes

### Data Persistence
⚠️ **Phase-1 uses in-memory storage only**
- All tasks are stored in RAM
- Tasks are **lost when the application exits**
- No files or databases are used
- This is intentional for Phase-1 educational demonstration

### Session Lifecycle
```bash
# Session 1
python src/main.py add "Task A"
python src/main.py list
# Output: [1] [ ] Task A

# <Application exits>

# Session 2 (new execution)
python src/main.py list
# Output: No tasks found.  <-- Tasks from Session 1 are gone
```

### Task ID Behavior
- IDs start at 1 and increment sequentially
- IDs are never reused within a session
- Deleted task IDs remain "skipped"

**Example**:
```bash
python src/main.py add "Task 1"  # ID: 1
python src/main.py add "Task 2"  # ID: 2
python src/main.py delete 1
python src/main.py add "Task 3"  # ID: 3 (NOT 1)
```

## Command Reference

| Command | Syntax | Description |
|---------|--------|-------------|
| **add** | `python src/main.py add "<title>" [--description "<desc>"]` | Create a new task |
| **list** | `python src/main.py list` | Display all tasks |
| **update** | `python src/main.py update <id> [--title "<title>"] [--description "<desc>"]` | Modify a task |
| **delete** | `python src/main.py delete <id>` | Remove a task |
| **complete** | `python src/main.py complete <id>` | Toggle task completion status |

## Getting Help

### General Help
```bash
python src/main.py --help
```

### Command-Specific Help
```bash
python src/main.py add --help
python src/main.py list --help
python src/main.py update --help
python src/main.py delete --help
python src/main.py complete --help
```

## Troubleshooting

### "command not found: python"
- Try `python3` instead of `python`
- Verify Python is installed: `python3 --version`

### "No module named ..."
- Ensure you're in the correct directory: `cd path/to/evolution-of-todo/phase-1`
- Verify Python 3.13+: `python --version`

### "Task with ID X not found"
- Use `python src/main.py list` to see all task IDs
- Remember: tasks don't persist between sessions

### Unexpected Behavior
- Verify you're using `src/main.py` as the entry point
- Check that title/description meet length constraints
- Ensure task IDs are positive integers

## Next Steps

- **Phase-2**: File-based persistence (tasks saved to disk)
- **Phase-3**: Database integration (SQLite, PostgreSQL)
- **Future Phases**: Web interface, multi-user support, advanced features

For now, enjoy the simplicity of Phase-1's in-memory CLI! 🚀

---

**Quick Reference Card**:
```bash
# Add task
python src/main.py add "Task title" [--description "Details"]

# List all
python src/main.py list

# Update
python src/main.py update <id> [--title "New"] [--description "New"]

# Complete/Uncomplete (toggle)
python src/main.py complete <id>

# Delete
python src/main.py delete <id>
```
