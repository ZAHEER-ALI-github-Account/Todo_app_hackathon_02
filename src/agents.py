"""
Agent classes for the Todo In-Memory Python Console App.

This module implements the agent-based architecture:
- TaskManagerSubAgent: Manages task operations using skills
- TodoAgent: Handles console input loop, parses commands, delegates to sub-agents
"""

from typing import Dict, List, Optional, Callable
import sys
import os

# Handle imports properly for both relative and direct execution
try:
    from .models import Task, TaskStorage
    from . import skills
except ImportError:
    # When running directly, add the src directory to the path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from models import Task, TaskStorage
    import skills


class TaskManagerSubAgent:
    """
    Sub-agent that manages task operations using skills.
    """
    def __init__(self, storage: TaskStorage):
        self.storage = storage

    def add_task(self, title: str, description: str = "") -> Optional[Task]:
        """Add a new task."""
        return skills.add_task(self.storage, title, description)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        return skills.delete_task(self.storage, task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Update a task's title or description."""
        return skills.update_task(self.storage, task_id, title, description)

    def list_tasks(self) -> List[Task]:
        """Get all tasks."""
        return skills.list_tasks(self.storage)

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete."""
        return skills.mark_complete(self.storage, task_id, True)

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete."""
        return skills.mark_complete(self.storage, task_id, False)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        return skills.get_task_by_id(self.storage, task_id)


class TodoAgent:
    """
    Main agent that handles console input, command parsing, and delegation.
    """
    def __init__(self):
        self.storage = TaskStorage()
        self.task_manager = TaskManagerSubAgent(self.storage)
        self.running = True
        self.commands: Dict[str, Callable] = {
            'add': self._handle_add,
            'delete': self._handle_delete,
            'update': self._handle_update,
            'list': self._handle_list,
            'view': self._handle_list,
            'complete': self._handle_complete,
            'mark': self._handle_complete,
            'help': self._handle_help,
            'exit': self._handle_exit,
            'quit': self._handle_exit
        }

    def _parse_command(self, user_input: str) -> tuple:
        """
        Parse user input into command and arguments.

        Args:
            user_input: Raw user input string

        Returns:
            tuple of (command, args_list)
        """
        parts = user_input.strip().split()
        if not parts:
            return '', []

        command = parts[0].lower()
        args = parts[1:]

        return command, args

    def _handle_add(self, args: List[str]) -> None:
        """Handle the 'add' command."""
        if len(args) < 1:
            print("Usage: add <title> [description]")
            return

        title = args[0]
        description = ' '.join(args[1:]) if len(args) > 1 else ""

        task = self.task_manager.add_task(title, description)
        if task:
            print(f"Task added with ID {task.id}.")

    def _handle_delete(self, args: List[str]) -> None:
        """Handle the 'delete' command."""
        if len(args) != 1:
            print("Usage: delete <id>")
            return

        try:
            task_id = int(args[0])
            success = self.task_manager.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted.")
        except ValueError:
            print("Error: Task ID must be a number")

    def _handle_update(self, args: List[str]) -> None:
        """Handle the 'update' command."""
        if len(args) < 2:
            print("Usage: update <id> <new_title> [new_description]")
            return

        try:
            task_id = int(args[0])

            # Find the first non-numeric argument after the ID to determine title start
            # For now, we'll assume title is the second argument and description follows
            title = args[1]
            description = ' '.join(args[2:]) if len(args) > 2 else None

            success = self.task_manager.update_task(task_id, title, description)
            if success:
                print(f"Task {task_id} updated.")
            else:
                print(f"Error: Failed to update task {task_id}")
        except ValueError:
            print("Error: Task ID must be a number")

    def _handle_list(self, args: List[str]) -> None:
        """Handle the 'list' or 'view' command."""
        tasks = self.task_manager.list_tasks()

        if not tasks:
            print("No tasks.")
            return

        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            print(f"{task.id}. {status} {task.title} - {task.description}")

    def _handle_complete(self, args: List[str]) -> None:
        """Handle the 'complete' or 'mark' command."""
        if len(args) != 1:
            print("Usage: complete <id> or mark <id>")
            return

        try:
            task_id = int(args[0])
            success = self.task_manager.mark_complete(task_id)
            if success:
                print(f"Task {task_id} marked as complete.")
        except ValueError:
            print("Error: Task ID must be a number")

    def _handle_help(self, args: List[str]) -> None:
        """Handle the 'help' command."""
        print("\nAvailable commands:")
        print("  add <title> [description]    - Add a new task")
        print("  delete <id>                  - Delete a task by ID")
        print("  update <id> <title> [desc]   - Update task details")
        print("  list or view                 - View all tasks")
        print("  complete <id> or mark <id>   - Mark task as complete")
        print("  help                         - Show this help message")
        print("  exit or quit                 - Exit the application")
        print("")

    def _handle_exit(self, args: List[str]) -> None:
        """Handle the 'exit' or 'quit' command."""
        self.running = False
        print("Goodbye!")

    def process_command(self, user_input: str) -> None:
        """
        Process a single command from the user.

        Args:
            user_input: Raw command string from user
        """
        command, args = self._parse_command(user_input)

        if command in self.commands:
            self.commands[command](args)
        else:
            print(f"Invalid command: '{command}'. Try 'help' for available commands.")

    def run(self) -> None:
        """Run the main console loop."""
        print("Welcome to the Todo Console App!")
        print("Type 'help' for available commands or 'exit' to quit.")

        while self.running:
            try:
                user_input = input("> ").strip()
                if user_input:
                    self.process_command(user_input)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                self.running = False
            except EOFError:
                print("\nGoodbye!")
                self.running = False