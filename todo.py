"""Simple command-line to-do list application.

Provides add, list, and complete commands to manage tasks stored in
todos.json in the current working directory.
"""

import argparse
import json
import os
import sys

TODO_FILE = "todos.json"


def load_todos():
    """Load todos from TODO_FILE.

    Returns a list of todo dicts. If the file does not exist or contains
    invalid JSON, returns an empty list.
    """
    if not os.path.exists(TODO_FILE):
        return []
    try:
        with open(TODO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print(
            "Warning: Could not read todos.json, starting with an empty list.",
            file=sys.stderr,
        )
        return []


def save_todos(todos):
    """Save the list of todos to TODO_FILE.

    Exits with status 1 if the file cannot be written.
    """
    try:
        with open(TODO_FILE, "w", encoding="utf-8") as f:
            json.dump(todos, f, indent=2)
    except OSError as e:
        print(f"Error: Unable to write to {TODO_FILE}: {e}", file=sys.stderr)
        sys.exit(1)


def add_task(task):
    """Add a new task with an auto‑incremented ID."""
    todos = load_todos()
    max_id = max((item.get("id", 0) for item in todos), default=0)
    new_id = max_id + 1
    todos.append({"id": new_id, "task": task, "done": False})
    save_todos(todos)
    print(f"Added task [{new_id}]: {task}")


def list_tasks():
    """Print all tasks."""
    todos = load_todos()
    if not todos:
        print("No tasks found.")
        return
    for item in todos:
        status = "x" if item.get("done") else " "
        print(f"[{item.get('id')}] [{status}] {item.get('task')}")


def complete_task(task_id):
    """Mark the task with the given ID as done.

    Exits with status 1 if the task ID is not found.
    """
    todos = load_todos()
    for item in todos:
        if item.get("id") == task_id:
            if item.get("done"):
                print(f"Task [{task_id}] is already completed.")
            else:
                item["done"] = True
                save_todos(todos)
                print(f"Task [{task_id}] marked as completed.")
            return
    print(f"Error: No task with ID {task_id} found.", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(prog="todo", description="Simple CLI to‑do list.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add command
    parser_add = subparsers.add_parser("add", help="Add a new task.")
    parser_add.add_argument("task", help="Description of the task.")

    # list command
    subparsers.add_parser("list", help="List all tasks.")

    # complete command
    parser_complete = subparsers.add_parser("complete", help="Mark a task as completed.")
    parser_complete.add_argument("id", type=int, help="ID of the task to complete.")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.task)
    elif args.command == "list":
        list_tasks()
    elif args.command == "complete":
        complete_task(args.id)


if __name__ == "__main__":
    main()
