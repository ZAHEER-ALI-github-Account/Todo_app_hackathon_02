"""
Skill functions for the Todo In-Memory Python Console App.

This module contains reusable functions for each core feature:
- add_task
- delete_task
- update_task
- list_tasks
- mark_complete

All skills accept storage as input to promote reusability.
"""

from typing import Optional, List
import sys
import os

# Handle imports properly for both relative and direct execution
try:
    from .models import Task, TaskStorage
except ImportError:
    # When running directly, add the src directory to the path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from models import Task, TaskStorage


def add_task(storage: TaskStorage, title: str, description: str = "") -> Optional[Task]:
    """
    Add a new task to storage.

    Args:
        storage: TaskStorage instance to add the task to
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)

    Returns:
        The created Task if successful, None if validation fails
    """
    try:
        return storage.add_task(title, description)
    except ValueError as e:
        print(f"Error adding task: {e}")
        return None


def delete_task(storage: TaskStorage, task_id: int) -> bool:
    """
    Delete a task by ID.

    Args:
        storage: TaskStorage instance to delete from
        task_id: ID of the task to delete

    Returns:
        True if task was deleted, False if task not found
    """
    success = storage.delete_task(task_id)
    if not success:
        print(f"Error: Task with ID {task_id} not found")
    return success


def update_task(storage: TaskStorage, task_id: int, title: str = None, description: str = None) -> bool:
    """
    Update a task's title or description.

    Args:
        storage: TaskStorage instance to update
        task_id: ID of the task to update
        title: New title (optional, 1-200 characters)
        description: New description (optional, max 1000 characters)

    Returns:
        True if task was updated, False if task not found or validation failed
    """
    if title is None and description is None:
        print("Error: At least one field (title or description) must be provided for update")
        return False

    success = storage.update_task(task_id, title, description)
    if not success:
        print(f"Error: Task with ID {task_id} not found or validation failed")
    return success


def list_tasks(storage: TaskStorage) -> List[Task]:
    """
    Get all tasks from storage.

    Args:
        storage: TaskStorage instance to get tasks from

    Returns:
        List of all tasks in storage
    """
    return storage.get_all_tasks()


def mark_complete(storage: TaskStorage, task_id: int, completed: bool = True) -> bool:
    """
    Mark a task as complete or incomplete.

    Args:
        storage: TaskStorage instance containing the task
        task_id: ID of the task to update
        completed: Boolean indicating completion status (default True)

    Returns:
        True if task was updated, False if task not found
    """
    success = storage.mark_task_complete(task_id, completed)
    if not success:
        print(f"Error: Task with ID {task_id} not found")
    return success


def get_task_by_id(storage: TaskStorage, task_id: int) -> Optional[Task]:
    """
    Get a specific task by ID.

    Args:
        storage: TaskStorage instance to search in
        task_id: ID of the task to retrieve

    Returns:
        Task if found, None if not found
    """
    return storage.get_task_by_id(task_id)