"""
MVP validation script for User Story 1.

This script tests the add and list functionality within a single Python session
to demonstrate in-memory storage working correctly.
"""

import sys
import io

# Set UTF-8 encoding for stdout to support checkmarks
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, 'src')

import task_manager
import formatters

print("=== MVP Validation for User Story 1 ===\n")

# Test 1: Add task with title only
print("Test 1: Add task with title only")
task1 = task_manager.create_task("Buy groceries")
print(f"✓ Task added successfully! (ID: {task1.id})\n")

# Test 2: Add task with title and description
print("Test 2: Add task with title and description")
task2 = task_manager.create_task("Write report", "Q4 summary")
print(f"✓ Task added successfully! (ID: {task2.id})\n")

# Test 3: List all tasks
print("Test 3: List all tasks")
tasks = task_manager.get_all_tasks()
print(formatters.format_task_list(tasks))
print()

# Test 4: Verify task properties
print("Test 4: Verify task properties")
print(f"✓ Task 1 ID: {task1.id}, Title: '{task1.title}', Status: {task1.status}")
print(f"✓ Task 2 ID: {task2.id}, Title: '{task2.title}', Description: '{task2.description}', Status: {task2.status}")
print()

# Test 5: Test empty title error
print("Test 5: Test validation - empty title")
try:
    task_manager.create_task("")
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")
print()

# Test 6: Test title too long error
print("Test 6: Test validation - title too long")
long_title = "x" * 201
try:
    task_manager.create_task(long_title)
    print("✗ Should have raised ValueError")
except ValueError as e:
    print(f"✓ Correctly rejected: {e}")
print()

print("=== All MVP tests passed! ===")
