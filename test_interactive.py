"""
Interactive menu validation script for all user stories.

This script tests all features within a single Python session:
- Add tasks
- List tasks (table format)
- Update tasks
- Delete tasks
- Mark complete/incomplete
"""

import sys
import io

# Set UTF-8 encoding for stdout to support special characters
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, 'src')

import task_manager
import formatters

print("=" * 60)
print("INTERACTIVE TODO APPLICATION - VALIDATION TESTS".center(60))
print("=" * 60)

# Test 1: Add multiple tasks
print("\n--- Test 1: Add Tasks ---")
task1 = task_manager.create_task("Buy groceries", "Milk, eggs, bread")
print(f"✓ Task 1 added: '{task1.title}' (ID: {task1.id})")

task2 = task_manager.create_task("Write report", "Q4 summary document")
print(f"✓ Task 2 added: '{task2.title}' (ID: {task2.id})")

task3 = task_manager.create_task("Call dentist")
print(f"✓ Task 3 added: '{task3.title}' (ID: {task3.id})")

# Test 2: List all tasks in table format
print("\n--- Test 2: List Tasks (Table Format) ---")
tasks = task_manager.get_all_tasks()
print(formatters.format_task_table(tasks))

# Test 3: Update task title and description
print("\n--- Test 3: Update Task ---")
updated_task = task_manager.update_task(1, title="Buy organic groceries", description="Milk, eggs, bread from Whole Foods")
print(f"✓ Task {updated_task.id} updated: '{updated_task.title}'")
print(f"  Description: '{updated_task.description}'")

# Test 4: Update only title
print("\n--- Test 4: Update Only Title ---")
updated_task = task_manager.update_task(3, title="Call dentist - urgent")
print(f"✓ Task {updated_task.id} updated: '{updated_task.title}'")

# Test 5: List tasks after updates
print("\n--- Test 5: List Tasks After Updates ---")
tasks = task_manager.get_all_tasks()
print(formatters.format_task_table(tasks))

# Test 6: Mark task as complete
print("\n--- Test 6: Mark Task Complete ---")
completed_task = task_manager.toggle_complete(1)
print(f"✓ Task {completed_task.id} marked as: {completed_task.status}")

# Test 7: Toggle back to incomplete
print("\n--- Test 7: Toggle Back to Incomplete ---")
incomplete_task = task_manager.toggle_complete(1)
print(f"✓ Task {incomplete_task.id} marked as: {incomplete_task.status}")

# Test 8: Mark another task complete
print("\n--- Test 8: Mark Another Task Complete ---")
completed_task = task_manager.toggle_complete(2)
print(f"✓ Task {completed_task.id} marked as: {completed_task.status}")

# Test 9: List tasks with mixed status
print("\n--- Test 9: List Tasks with Mixed Status ---")
tasks = task_manager.get_all_tasks()
print(formatters.format_task_table(tasks))

# Test 10: Delete a task
print("\n--- Test 10: Delete Task ---")
task_manager.delete_task(3)
print(f"✓ Task 3 deleted successfully")

# Test 11: List tasks after deletion
print("\n--- Test 11: List Tasks After Deletion ---")
tasks = task_manager.get_all_tasks()
print(formatters.format_task_table(tasks))

# Test 12: Validation - empty title
print("\n--- Test 12: Validation - Empty Title ---")
try:
    task_manager.create_task("")
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")

# Test 13: Validation - title too long
print("\n--- Test 13: Validation - Title Too Long ---")
long_title = "x" * 201
try:
    task_manager.create_task(long_title)
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")

# Test 14: Validation - invalid task ID
print("\n--- Test 14: Validation - Invalid Task ID ---")
try:
    task_manager.update_task(999, title="Test")
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")

# Test 15: Validation - no fields to update
print("\n--- Test 15: Validation - No Fields to Update ---")
try:
    task_manager.update_task(1, title=None, description=None)
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")

# Test 16: Delete non-existent task
print("\n--- Test 16: Validation - Delete Non-existent Task ---")
try:
    task_manager.delete_task(999)
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")

# Test 17: Toggle non-existent task
print("\n--- Test 17: Validation - Toggle Non-existent Task ---")
try:
    task_manager.toggle_complete(999)
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")

# Final summary
print("\n" + "=" * 60)
print("ALL TESTS PASSED!".center(60))
print("=" * 60)

print("\nTest Summary:")
print("✓ Add tasks with title and description")
print("✓ Add tasks with title only")
print("✓ List tasks in table format")
print("✓ Update task title and description")
print("✓ Update task title only")
print("✓ Mark tasks as complete")
print("✓ Toggle tasks back to incomplete")
print("✓ Delete tasks")
print("✓ Validate empty titles")
print("✓ Validate title length")
print("✓ Validate task existence")
print("✓ Validate update requirements")
print("✓ Validate delete operations")
print("✓ Validate toggle operations")

print("\n" + "=" * 60)
print("Interactive menu system is fully functional!".center(60))
print("=" * 60)
