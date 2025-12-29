"""
Main entry point for the In-Memory Todo CLI Application.

This is the SOLE ENTRY POINT for running the application.
Provides an interactive menu-based interface for managing todo tasks.
"""

import sys
import io

# Set UTF-8 encoding for stdout/stderr to support special characters
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

import task_manager
import formatters


def display_menu():
    """Display the main menu."""
    print("\n" + "●○●○●○●○●○●" * 4)
    print("TODO APPLICATION".center(40))
    print("●○●○●○●○●○●" * 4)
    print("\n1. Add Task ➕")
    print("2. List Tasks 📋")
    print("3. Update Task ✏️")
    print("4. Delete Task 🗑️")
    print("5. Mark Complete/Incomplete ✔️")
    print("6. Exit 🚪")
    print()


def get_int_input(prompt: str) -> int:
    """
    Get integer input from user with validation.

    Args:
        prompt: The prompt to display

    Returns:
        Valid integer input

    Raises:
        ValueError: If input is not a valid integer
    """
    value = input(prompt).strip()
    return int(value)


def get_string_input(prompt: str, allow_empty: bool = False) -> str:
    """
    Get string input from user.

    Args:
        prompt: The prompt to display
        allow_empty: Whether to allow empty input

    Returns:
        User input string (or None if empty and allowed)
    """
    value = input(prompt).strip()
    if not value and allow_empty:
        return None
    return value


def handle_add_task():
    """Handle the Add Task menu option."""
    print("\n✎﹏﹏﹏﹏ Add Task ﹏﹏﹏﹏✎")
    try:
        title = get_string_input("Enter task title: ")
        description = get_string_input("Enter task description (or press Enter to skip): ", allow_empty=True)

        if description is None:
            description = ""

        task = task_manager.create_task(title, description)
        print(f"\n✓ Task added successfully! (ID: {task.id})")

    except ValueError as e:
        print(f"\n✗ Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def handle_list_tasks():
    """Handle the List Tasks menu option."""
    print("\n ≔ List Tasks ≔ ")
    try:
        tasks = task_manager.get_all_tasks()
        print("\n" + formatters.format_task_table(tasks))

    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def handle_update_task():
    """Handle the Update Task menu option."""
    print("\n✎﹏﹏﹏﹏ Update Task ﹏﹏﹏﹏✎")
    try:
        task_id = get_int_input("Enter task ID to update: ")

        print("(Press Enter to skip a field and keep current value)")
        title = get_string_input("Enter new title: ", allow_empty=True)
        description = get_string_input("Enter new description: ", allow_empty=True)

        # Check if at least one field provided
        if title is None and description is None:
            print("\n✗ Error: At least one field must be provided")
            return

        task = task_manager.update_task(task_id, title, description)
        print(f"\n✓ Task {task_id} updated successfully!")

    except ValueError as e:
        print(f"\n✗ Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def handle_delete_task():
    """Handle the Delete Task menu option."""
    print("\n 🗑️ Delete Task 🗑️ ")
    try:
        task_id = get_int_input("Enter task ID to delete: ")

        # Confirm deletion
        confirm = get_string_input(f"Are you sure you want to delete task {task_id}? (yes/no): ")
        if confirm.lower() not in ['yes', 'y']:
            print("\n✗ Deletion cancelled")
            return

        task_manager.delete_task(task_id)
        print(f"\n✓ Task {task_id} deleted successfully!")

    except ValueError as e:
        print(f"\n✗ Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def handle_toggle_complete():
    """Handle the Mark Complete/Incomplete menu option."""
    print("\n ✔️ Mark Complete/Incomplete  ✔️")
    try:
        task_id = get_int_input("Enter task ID to toggle: ")

        task = task_manager.toggle_complete(task_id)
        status_text = "complete" if task.status == "complete" else "incomplete"
        print(f"\n✓ Task {task_id} marked as {status_text}!")

    except ValueError as e:
        print(f"\n✗ Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def main():
    """
    Main application entry point.

    Displays an interactive menu and processes user selections.
    """
    print("\nWelcome to the Todo Application!")
    print("All tasks are stored in memory and will be lost when you exit.")

    while True:
        try:
            display_menu()
            choice = get_string_input("Enter your choice (1-6): ")

            if choice == "1":
                handle_add_task()
            elif choice == "2":
                handle_list_tasks()
            elif choice == "3":
                handle_update_task()
            elif choice == "4":
                handle_delete_task()
            elif choice == "5":
                handle_toggle_complete()
            elif choice == "6":
                print("\n" + "=" * 50)
                print("Thank you for using Todo Application!".center(50))
                print("=" * 50 + "\n")
                sys.exit(0)
            else:
                print("\n✗ Invalid choice. Please enter a number between 1 and 6.")

        except KeyboardInterrupt:
            print("\n\n" + "=" * 50)
            print("Application interrupted. Goodbye!".center(50))
            print("=" * 50 + "\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")


if __name__ == "__main__":
    main()
