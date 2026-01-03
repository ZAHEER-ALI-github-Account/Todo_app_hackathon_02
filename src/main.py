#!/usr/bin/env python3
"""
Entry point for the Todo In-Memory Python Console App.

This module initializes the TodoAgent and starts the application loop.
"""

from .agents import TodoAgent


def main():
    """
    Main entry point for the application.
    Initializes the TodoAgent and runs the application loop.
    """
    print("Starting Todo Console App...")
    agent = TodoAgent()
    agent.run()


if __name__ == "__main__":
    # When running as main module, need to handle the relative imports differently
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    agent = TodoAgent()
    agent.run()