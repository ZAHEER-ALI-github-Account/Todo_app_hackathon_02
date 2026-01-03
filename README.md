# Todo In-Memory Python Console App

A command-line todo application that stores tasks in memory. This app allows users to manage a list of tasks via console inputs, with data persisting only during the runtime session (in-memory).

## Features

- **Add Task**: Create new todo items with a title and description
- **Delete Task**: Remove tasks from the list by ID
- **Update Task**: Modify existing task details (title or description)
- **View Task List**: Display all tasks with IDs, titles, descriptions, and completion status
- **Mark as Complete**: Toggle task completion status (complete/incomplete)

## Prerequisites

- Python 3.13+
- UV (for dependency management, if needed)

## Setup

1. Clone the repository
2. Install dependencies (if any): `uv sync` (or `pip install -r requirements.txt` if using pip)
3. Run the application: `python -m src.main`

## How to Run

```bash
# Navigate to the project directory
cd todo-app

# Run the application
python -m src.main
```

## Available Commands

- `add <title> [description]` - Add a new task
- `delete <id>` - Delete a task by ID
- `update <id> <new_title> [new_description]` - Update task details
- `list` or `view` - View all tasks
- `complete <id>` or `mark <id>` - Mark task as complete
- `help` - Show help message
- `exit` or `quit` - Exit the application

## Example Usage

```
> add Buy milk Get from store
Task added with ID 1.

> add Call mom
Task added with ID 2.

> list
1. [ ] Buy milk - Get from store
2. [ ] Call mom -

> complete 1
Task 1 marked as complete.

> list
1. [x] Buy milk - Get from store
2. [ ] Call mom -

> update 2 Call mother
Task 2 updated.

> list
1. [x] Buy milk - Get from store
2. [ ] Call mother -

> delete 2
Task 2 deleted.

> list
1. [x] Buy milk - Get from store

> exit
Goodbye!
```

## Data Model

Each task contains:
- `id`: Integer (auto-incremented unique identifier)
- `title`: String (required, 1-200 characters)
- `description`: String (optional, max 1000 characters)
- `completed`: Boolean (default False)
- `created_at`: Datetime (timestamp when task was created)

## Architecture

This application uses an agent-based architecture:
- **Main Agent (TodoAgent)**: Handles console input loop, parses commands, delegates to sub-agents
- **Sub-Agent (TaskManagerSubAgent)**: Manages task operations using skills
- **Skills**: Reusable functions for each feature (add_task, delete_task, etc.)

## Limitations

- Data is stored in memory only and will be lost when the application exits
- No persistent storage mechanism
- No multi-user support

## File Structure

```
src/
├── main.py          # Entry point
├── agents.py        # Agent classes (TodoAgent, TaskManagerSubAgent)
├── skills.py        # Skill functions (add_task, delete_task, etc.)
└── models.py        # Task data model and storage
```