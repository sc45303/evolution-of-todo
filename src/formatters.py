"""
Output formatting module.

This module handles all output formatting, ensuring consistent and user-friendly
presentation of task information, lists, and operation results.
"""

from typing import List
from task_store import Task


def format_task(task: Task) -> str:
    """
    Format a single task for display.

    Args:
        task: The Task object to format

    Returns:
        Formatted string representation of the task
    """
    status_icon = "✓" if task.status == "complete" else " "
    if task.description:
        return f"[{task.id}] [{status_icon}] {task.title} ({task.description})"
    else:
        return f"[{task.id}] [{status_icon}] {task.title}"


def format_task_list(tasks: List[Task]) -> str:
    """
    Format a list of tasks for display.

    Args:
        tasks: List of Task objects to format

    Returns:
        Formatted string with all tasks, or "No tasks found." if empty
    """
    if not tasks:
        return "No tasks found."

    lines = ["Tasks:"]
    for task in tasks:
        lines.append(format_task(task))
    return "\n".join(lines)


def format_task_table(tasks: List[Task]) -> str:
    """
    Format a list of tasks as a table.

    Args:
        tasks: List of Task objects to format

    Returns:
        Formatted table string with headers and rows
    """
    if not tasks:
        return "No tasks found."

    # Calculate column widths
    id_width = max(len("ID"), max(len(str(task.id)) for task in tasks))
    title_width = max(len("Title"), max(len(task.title) for task in tasks))
    desc_width = max(len("Description"), max(len(task.description) for task in tasks))
    status_width = len("Incomplete")  # "Incomplete" is longer than "Complete"

    # Ensure minimum widths for readability
    title_width = max(title_width, 10)
    desc_width = max(desc_width, 15)

    # Build header
    header = f"{'ID':<{id_width}} | {'Title':<{title_width}} | {'Description':<{desc_width}} | {'Status':<{status_width}}"
    separator = "-" * len(header)

    # Build rows
    rows = []
    for task in tasks:
        status_text = "Complete" if task.status == "complete" else "Incomplete"
        row = f"{task.id:<{id_width}} | {task.title:<{title_width}} | {task.description:<{desc_width}} | {status_text:<{status_width}}"
        rows.append(row)

    # Combine all parts
    return "\n".join([header, separator] + rows)


def format_error(message: str) -> str:
    """
    Format an error message.

    Args:
        message: The error message to format

    Returns:
        Formatted error message
    """
    return f"Error: {message}"


def format_success(message: str) -> str:
    """
    Format a success message.

    Args:
        message: The success message to format

    Returns:
        Formatted success message
    """
    return message
