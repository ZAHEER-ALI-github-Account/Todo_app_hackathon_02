#!/usr/bin/env python3
"""
Demo script for the Todo In-Memory Python Console App.

This script demonstrates all the functionality of the todo app.
"""

import sys
import os
sys.path.insert(0, os.path.abspath('src'))

from agents import TodoAgent

def demo():
    """Run a demonstration of the todo app functionality."""
    print("=== Todo App Demo ===")

    # Create an agent instance
    agent = TodoAgent()

    print("\\nAdding tasks...")
    agent.process_command("add Buy milk")
    agent.process_command("add Call dentist")
    agent.process_command("add Finish project")

    print("\\nViewing all tasks...")
    agent.process_command("list")

    print("\\nMarking task 1 as complete...")
    agent.process_command("complete 1")

    print("\\nViewing tasks after marking complete...")
    agent.process_command("list")

    print("\\nUpdating task 2...")
    agent.process_command("update 2 Call doctor")

    print("\\nViewing tasks after update...")
    agent.process_command("list")

    print("\\nDeleting task 3...")
    agent.process_command("delete 3")

    print("\\nFinal task list...")
    agent.process_command("list")

    print("\\nShowing help...")
    agent.process_command("help")

    print("\\nDemo completed!")

if __name__ == "__main__":
    demo()