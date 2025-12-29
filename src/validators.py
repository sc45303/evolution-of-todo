"""
Input validation module.

This module provides validation functions for user input before it reaches
business logic, ensuring data integrity and preventing invalid operations.
"""

from typing import Tuple
from task_store import exists


def validate_title(title: str) -> Tuple[bool, str]:
    """
    Validate task title.

    Args:
        title: The title to validate

    Returns:
        Tuple of (is_valid, error_message)
        - (True, "") if valid
        - (False, error_message) if invalid
    """
    if not title or not title.strip():
        return (False, "Title cannot be empty or only whitespace")
    if len(title) > 200:
        return (False, f"Title must be 200 characters or less (got {len(title)} characters)")
    return (True, "")


def validate_description(description: str) -> Tuple[bool, str]:
    """
    Validate task description.

    Args:
        description: The description to validate

    Returns:
        Tuple of (is_valid, error_message)
        - (True, "") if valid
        - (False, error_message) if invalid
    """
    if len(description) > 1000:
        return (False, f"Description must be 1000 characters or less (got {len(description)} characters)")
    return (True, "")


def validate_task_exists(task_id: int) -> Tuple[bool, str]:
    """
    Validate that a task ID exists in storage.

    Args:
        task_id: The task ID to validate

    Returns:
        Tuple of (is_valid, error_message)
        - (True, "") if task exists
        - (False, error_message) if task not found or invalid ID
    """
    if not isinstance(task_id, int) or task_id < 1:
        return (False, "Task ID must be a positive integer")
    if not exists(task_id):
        return (False, f"Task with ID {task_id} not found")
    return (True, "")
