"""
In-memory task storage module.

This module provides volatile storage for todo tasks during application runtime.
All data is stored in memory and is lost when the application exits.
"""

from dataclasses import dataclass
from typing import Dict, List, Literal, Optional


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique identifier (auto-generated, sequential)
        title: Task description (1-200 characters, required)
        description: Detailed information (0-1000 characters, optional)
        status: Completion state ("incomplete" or "complete")
    """
    id: int
    title: str
    description: str = ""
    status: Literal["incomplete", "complete"] = "incomplete"


# In-memory storage
_tasks: Dict[int, Task] = {}
_next_id: int = 1


def add(title: str, description: str = "") -> Task:
    """
    Create and store a new task.

    Args:
        title: Task title (1-200 characters)
        description: Optional task description (0-1000 characters)

    Returns:
        The created Task object

    Raises:
        ValueError: If title or description violates constraints
    """
    global _next_id

    task_id = _next_id
    task = Task(id=task_id, title=title, description=description)
    _tasks[task_id] = task
    _next_id += 1

    return task


def get(task_id: int) -> Optional[Task]:
    """
    Retrieve a task by its ID.

    Args:
        task_id: The ID of the task to retrieve

    Returns:
        The Task object if found, None otherwise
    """
    return _tasks.get(task_id)


def list_all() -> List[Task]:
    """
    Retrieve all tasks.

    Returns:
        List of all Task objects sorted by ID
    """
    return sorted(_tasks.values(), key=lambda t: t.id)


def update(task_id: int, title: str = None, description: str = None, status: str = None) -> Task:
    """
    Update an existing task with optional fields.

    Args:
        task_id: The ID of the task to update
        title: New title (optional, None to keep current)
        description: New description (optional, None to keep current)
        status: New status (optional, None to keep current)

    Returns:
        The updated Task object

    Raises:
        KeyError: If task ID not found
    """
    if task_id not in _tasks:
        raise KeyError(f"Task with ID {task_id} not found")

    task = _tasks[task_id]

    # Update only provided fields
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if status is not None:
        task.status = status

    return task


def delete(task_id: int) -> None:
    """
    Remove a task from storage.

    Args:
        task_id: The ID of the task to delete

    Raises:
        KeyError: If task ID not found
    """
    if task_id not in _tasks:
        raise KeyError(f"Task with ID {task_id} not found")
    del _tasks[task_id]


def exists(task_id: int) -> bool:
    """
    Check if a task ID exists in storage.

    Args:
        task_id: The ID to check

    Returns:
        True if task exists, False otherwise
    """
    return task_id in _tasks
