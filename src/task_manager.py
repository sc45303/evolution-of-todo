"""
Task lifecycle management module.

This module handles business logic for task operations including creation,
retrieval, updates, deletion, and completion toggling.
"""

from typing import List
import task_store
import validators
from task_store import Task


def create_task(title: str, description: str = "") -> Task:
    """
    Create a new task with validation.

    Args:
        title: Task title (1-200 characters, required)
        description: Task description (0-1000 characters, optional)

    Returns:
        The created Task object

    Raises:
        ValueError: If validation fails
    """
    # Validate title
    title_valid, title_error = validators.validate_title(title)
    if not title_valid:
        raise ValueError(title_error)

    # Validate description
    desc_valid, desc_error = validators.validate_description(description)
    if not desc_valid:
        raise ValueError(desc_error)

    # Create and store task
    task = task_store.add(title, description)
    return task


def get_all_tasks() -> List[Task]:
    """
    Retrieve all tasks.

    Returns:
        List of all Task objects sorted by ID
    """
    return task_store.list_all()


def update_task(task_id: int, title: str = None, description: str = None) -> Task:
    """
    Update an existing task's title and/or description.

    Args:
        task_id: ID of the task to update
        title: New title (optional, None to keep current)
        description: New description (optional, None to keep current)

    Returns:
        The updated Task object

    Raises:
        ValueError: If validation fails or task not found
    """
    # Validate task exists
    exists_valid, exists_error = validators.validate_task_exists(task_id)
    if not exists_valid:
        raise ValueError(exists_error)

    # At least one field must be provided
    if title is None and description is None:
        raise ValueError("At least one field (title or description) must be provided for update")

    # Validate new title if provided
    if title is not None:
        title_valid, title_error = validators.validate_title(title)
        if not title_valid:
            raise ValueError(title_error)

    # Validate new description if provided
    if description is not None:
        desc_valid, desc_error = validators.validate_description(description)
        if not desc_valid:
            raise ValueError(desc_error)

    # Update task
    task = task_store.update(task_id, title, description)
    return task


def delete_task(task_id: int) -> None:
    """
    Delete a task by ID.

    Args:
        task_id: ID of the task to delete

    Raises:
        ValueError: If task not found
    """
    # Validate task exists
    exists_valid, exists_error = validators.validate_task_exists(task_id)
    if not exists_valid:
        raise ValueError(exists_error)

    # Delete task
    task_store.delete(task_id)


def toggle_complete(task_id: int) -> Task:
    """
    Toggle task completion status between incomplete and complete.

    Args:
        task_id: ID of the task to toggle

    Returns:
        The updated Task object

    Raises:
        ValueError: If task not found
    """
    # Validate task exists
    exists_valid, exists_error = validators.validate_task_exists(task_id)
    if not exists_valid:
        raise ValueError(exists_error)

    # Get current task
    task = task_store.get(task_id)

    # Toggle status
    new_status = "complete" if task.status == "incomplete" else "incomplete"

    # Update task with new status
    updated_task = task_store.update(task_id, status=new_status)
    return updated_task
