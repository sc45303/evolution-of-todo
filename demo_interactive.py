"""
Demo script to showcase the interactive Todo application functionality.

This demonstrates what the interactive menu looks like and how it works,
without requiring actual user input.
"""

import sys
import io

# Set UTF-8 encoding for stdout to support special characters
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, 'src')

import task_manager
import formatters

def print_menu():
    """Display the main menu."""
    print("\n" + "‿‿‿‿" * 50)
    print("TODO APPLICATION".center(50))
    print("=" * 50)
    print("\n1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print()

def simulate_interaction(action_description, action_func):
    """Simulate a user interaction."""
    print(f"\n>>> USER ACTION: {action_description}")
    action_func()
    input("Press Enter to continue...")

print("=" * 70)
print("INTERACTIVE TODO APPLICATION - LIVE DEMO".center(70))
print("=" * 70)
print("\nWelcome to the Todo Application!")
print("All tasks are stored in memory and will be lost when you exit.")

# Demo sequence
print_menu()
print("Enter your choice (1-6): 1")

# Action 1: Add first task
print("\n--- Add Task ---")
print("Enter task title: Buy groceries")
print("Enter task description (or press Enter to skip): Milk, eggs, bread")
task1 = task_manager.create_task("Buy groceries", "Milk, eggs, bread")
print(f"\n✓ Task added successfully! (ID: {task1.id})")
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 1")

# Action 2: Add second task
print("\n--- Add Task ---")
print("Enter task title: Write report")
print("Enter task description (or press Enter to skip): Q4 summary document")
task2 = task_manager.create_task("Write report", "Q4 summary document")
print(f"\n✓ Task added successfully! (ID: {task2.id})")
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 1")

# Action 3: Add third task
print("\n--- Add Task ---")
print("Enter task title: Call dentist")
print("Enter task description (or press Enter to skip): [Enter]")
task3 = task_manager.create_task("Call dentist")
print(f"\n✓ Task added successfully! (ID: {task3.id})")
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 2")

# Action 4: List all tasks
print("\n--- List Tasks ---")
tasks = task_manager.get_all_tasks()
print("\n" + formatters.format_task_table(tasks))
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 5")

# Action 5: Mark task complete
print("\n--- Mark Complete/Incomplete ---")
print("Enter task ID to toggle: 1")
task = task_manager.toggle_complete(1)
print(f"\n✓ Task {task.id} marked as {task.status}!")
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 2")

# Action 6: List tasks with updated status
print("\n--- List Tasks ---")
tasks = task_manager.get_all_tasks()
print("\n" + formatters.format_task_table(tasks))
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 3")

# Action 7: Update task
print("\n--- Update Task ---")
print("Enter task ID to update: 3")
print("(Press Enter to skip a field and keep current value)")
print("Enter new title: Call dentist - urgent")
print("Enter new description: Appointment needed this week")
task = task_manager.update_task(3, "Call dentist - urgent", "Appointment needed this week")
print(f"\n✓ Task {task.id} updated successfully!")
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 2")

# Action 8: List tasks after update
print("\n--- List Tasks ---")
tasks = task_manager.get_all_tasks()
print("\n" + formatters.format_task_table(tasks))
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 4")

# Action 9: Delete task
print("\n--- Delete Task ---")
print("Enter task ID to delete: 2")
print("Are you sure you want to delete task 2? (yes/no): yes")
task_manager.delete_task(2)
print(f"\n✓ Task 2 deleted successfully!")
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 2")

# Action 10: List final tasks
print("\n--- List Tasks ---")
tasks = task_manager.get_all_tasks()
print("\n" + formatters.format_task_table(tasks))
input("\nPress Enter to continue...")

# Show menu again
print_menu()
print("Enter your choice (1-6): 6")

# Exit
print("\n" + "=" * 50)
print("Thank you for using Todo Application!".center(50))
print("=" * 50 + "\n")

print("\n" + "=" * 70)
print("DEMO COMPLETE!".center(70))
print("=" * 70)
print("\nAll features demonstrated:")
print("✓ Interactive menu with formatted heading")
print("✓ Add tasks with title and description")
print("✓ Add tasks with title only")
print("✓ List tasks in formatted table")
print("✓ Mark tasks as complete")
print("✓ Update task title and description")
print("✓ Delete tasks")
print("✓ Auto-return to menu after each operation")
print("✓ Graceful exit")
print("\nTo run the actual interactive application:")
print("  python src/main.py")
