# Interactive Todo Application - User Guide

## Overview

This is a **Phase-1 In-Memory Python Todo CLI Application** with an interactive menu-based interface. All tasks are stored in memory only and will be lost when the application exits.

## How to Run

### Start the Interactive Application

```bash
python src/main.py
```

The application will display a menu and wait for your input. After completing any operation, you'll automatically return to the main menu.

### Run Automated Tests

```bash
# Run comprehensive validation tests (17 tests)
python test_interactive.py
```

## Main Menu

When you start the application, you'll see:

```
==================================================
                 TODO APPLICATION
==================================================

1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
```

## Features

### 1. Add Task

- **Input**: Choose option `1`
- **Prompts**:
  - Task title (required)
  - Task description (optional - press Enter to skip)
- **Output**: Confirmation with task ID

**Example:**
```
--- Add Task ---
Enter task title: Buy groceries
Enter task description (or press Enter to skip): Milk, eggs, bread

✓ Task added successfully! (ID: 1)
```

### 2. List Tasks

- **Input**: Choose option `2`
- **Output**: Formatted table with all tasks

**Example:**
```
--- List Tasks ---

ID | Title         | Description         | Status
-----------------------------------------------------
1  | Buy groceries | Milk, eggs, bread   | Incomplete
2  | Write report  | Q4 summary document | Complete
3  | Call dentist  |                     | Incomplete
```

**Empty List:**
```
--- List Tasks ---

No tasks found.
```

### 3. Update Task

- **Input**: Choose option `3`
- **Prompts**:
  - Task ID to update
  - New title (press Enter to keep current)
  - New description (press Enter to keep current)
- **Output**: Confirmation message

**Example:**
```
--- Update Task ---
Enter task ID to update: 1
(Press Enter to skip a field and keep current value)
Enter new title: Buy organic groceries
Enter new description: Milk, eggs, bread from Whole Foods

✓ Task 1 updated successfully!
```

**Update Title Only:**
```
--- Update Task ---
Enter task ID to update: 3
(Press Enter to skip a field and keep current value)
Enter new title: Call dentist - urgent
Enter new description: [Enter]

✓ Task 3 updated successfully!
```

### 4. Delete Task

- **Input**: Choose option `4`
- **Prompts**:
  - Task ID to delete
  - Confirmation (yes/no)
- **Output**: Confirmation message

**Example:**
```
--- Delete Task ---
Enter task ID to delete: 2
Are you sure you want to delete task 2? (yes/no): yes

✓ Task 2 deleted successfully!
```

**Cancelled Deletion:**
```
--- Delete Task ---
Enter task ID to delete: 1
Are you sure you want to delete task 1? (yes/no): no

✗ Deletion cancelled
```

### 5. Mark Complete/Incomplete

- **Input**: Choose option `5`
- **Prompts**: Task ID to toggle
- **Output**: New status (automatically toggles between complete/incomplete)

**Example:**
```
--- Mark Complete/Incomplete ---
Enter task ID to toggle: 1

✓ Task 1 marked as complete!
```

**Toggle Back:**
```
--- Mark Complete/Incomplete ---
Enter task ID to toggle: 1

✓ Task 1 marked as incomplete!
```

### 6. Exit

- **Input**: Choose option `6`
- **Output**: Goodbye message and application exits

**Example:**
```
==================================================
      Thank you for using Todo Application!
==================================================
```

## Input Validation

The application validates all inputs and provides clear error messages:

### Empty Title
```
--- Add Task ---
Enter task title: [Enter]
Enter task description (or press Enter to skip):

✗ Error: Title cannot be empty or only whitespace
```

### Title Too Long
```
--- Add Task ---
Enter task title: [201 characters]

✗ Error: Title must be 200 characters or less (got 201 characters)
```

### Invalid Task ID
```
--- Update Task ---
Enter task ID to update: 999

✗ Error: Task with ID 999 not found
```

### No Fields to Update
```
--- Update Task ---
Enter task ID to update: 1
(Press Enter to skip a field and keep current value)
Enter new title: [Enter]
Enter new description: [Enter]

✗ Error: At least one field must be provided
```

### Invalid Choice
```
Enter your choice (1-6): 9

✗ Invalid choice. Please enter a number between 1 and 6.
```

## Keyboard Shortcuts

- **Ctrl+C**: Exit the application immediately

```
Application interrupted. Goodbye!
```

## Phase-1 Constraints

- ✅ **In-Memory Only**: All tasks stored in RAM, lost on exit
- ✅ **No Persistence**: No files, databases, or network access
- ✅ **Single Entry Point**: `src/main.py` is the only executable
- ✅ **No External Dependencies**: Python 3.13+ standard library only

## Data Constraints

| Field       | Constraint                    |
|-------------|-------------------------------|
| ID          | Unique, auto-incremented (1+) |
| Title       | 1-200 characters (required)   |
| Description | 0-1000 characters (optional)  |
| Status      | "Incomplete" or "Complete"    |

## Example Session

```bash
$ python src/main.py

Welcome to the Todo Application!
All tasks are stored in memory and will be lost when you exit.

==================================================
                 TODO APPLICATION
==================================================

1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 1

--- Add Task ---
Enter task title: Buy groceries
Enter task description (or press Enter to skip): Milk, eggs, bread

✓ Task added successfully! (ID: 1)

==================================================
                 TODO APPLICATION
==================================================
[Menu repeats...]

Enter your choice (1-6): 2

--- List Tasks ---

ID | Title         | Description       | Status
---------------------------------------------------
1  | Buy groceries | Milk, eggs, bread | Incomplete

[Menu repeats...]

Enter your choice (1-6): 5

--- Mark Complete/Incomplete ---
Enter task ID to toggle: 1

✓ Task 1 marked as complete!

[Menu repeats...]

Enter your choice (1-6): 2

--- List Tasks ---

ID | Title         | Description       | Status
-------------------------------------------------
1  | Buy groceries | Milk, eggs, bread | Complete

[Menu repeats...]

Enter your choice (1-6): 6

==================================================
      Thank you for using Todo Application!
==================================================
```

## Technical Details

### Architecture
- **task_store.py**: In-memory storage with Task dataclass
- **validators.py**: Input validation functions
- **formatters.py**: Output formatting (table display)
- **task_manager.py**: Business logic (CRUD operations)
- **main.py**: Interactive menu interface

### Validation Rules
- Title: Non-empty, 1-200 characters
- Description: 0-1000 characters
- Task ID: Must exist in storage
- Update: At least one field required
- Delete: Confirmation required

### Status Display
- **Incomplete**: Default status for new tasks
- **Complete**: Task marked as done
- Toggle switches between the two states

## Troubleshooting

### Application won't start
- Ensure Python 3.13+ is installed
- Run from project directory: `phase-1/`
- Check that `src/` directory exists

### Unicode characters not displaying
- The application automatically configures UTF-8 encoding on Windows
- If issues persist, ensure your terminal supports UTF-8

### Tasks disappear after closing
- This is **expected behavior** for Phase-1
- All tasks are stored in memory only
- Tasks are intentionally lost when application exits

## Support

For issues or questions:
- Review the test suite: `test_interactive.py`
- Check validation: All inputs are validated with clear error messages
- Refer to the constitution: `.specify/memory/constitution.md`

---

**Version**: Phase-1 v1.0
**Python**: 3.13+
**Dependencies**: None (standard library only)
**Storage**: In-memory (volatile)
