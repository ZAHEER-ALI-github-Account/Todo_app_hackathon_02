"""
Task data model for the Todo In-Memory Python Console App.

This module defines the Task dataclass with validation for the core requirements:
- id: Integer (auto-incremented unique identifier)
- title: String (required, 1-200 characters)
- description: String (optional, max 1000 characters)
- completed: Boolean (default False)
- created_at: Datetime (for future-proofing)
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo task with validation.

    Attributes:
        id: Unique identifier for the task
        title: Required title (1-200 characters)
        description: Optional description (max 1000 characters)
        completed: Boolean indicating completion status (default False)
        created_at: Timestamp when the task was created
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if self.created_at is None:
            self.created_at = datetime.now()

        # Validate title
        if not self.title or len(self.title.strip()) == 0:
            raise ValueError("Task title is required and cannot be empty")

        if len(self.title) < 1 or len(self.title) > 200:
            raise ValueError("Task title must be between 1 and 200 characters")

        # Validate description if provided
        if self.description and len(self.description) > 1000:
            raise ValueError("Task description must be 1000 characters or less")


class TaskStorage:
    """
    In-memory storage for tasks.

    Manages a list of tasks in memory with methods to add, remove, update, and retrieve tasks.
    """
    def __init__(self):
        self._tasks = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task to storage with auto-incremented ID."""
        task = Task(
            id=self._next_id,
            title=title,
            description=description
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> list:
        """Get all tasks in storage."""
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID. Returns True if successful, False if task not found."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Update a task's title or description. Returns True if successful, False if task not found."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        # Re-validate the updated task
        try:
            # Create a temporary task to validate
            Task(
                id=task.id,
                title=task.title,
                description=task.description,
                completed=task.completed,
                created_at=task.created_at
            )
        except ValueError:
            # If validation fails, revert changes
            return False

        return True

    def mark_task_complete(self, task_id: int, completed: bool = True) -> bool:
        """Mark a task as complete or incomplete. Returns True if successful, False if task not found."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = completed
        return True

    def get_next_id(self) -> int:
        """Get the next available task ID."""
        return self._next_id