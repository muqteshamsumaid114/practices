# Simple To‑Do List CLI

## Prerequisites

- Python 3.7 or newer

## Installation

Copy `todo.py` and `README.md` into a directory of your choice. No additional packages are required.

## Usage

The script stores tasks in a file named `todos.json` in the current working directory.

```sh
# Add a new task
python todo.py add "Buy groceries"

# List all tasks
python todo.py list

# Mark a task as completed (replace 1 with the task ID)
python todo.py complete 1
```

### Output examples

- Adding a task:

```
Added task [1]: Buy groceries
```

- Listing tasks:

```
[1] [ ] Buy groceries
[2] [x] Read a book
```

- Completing a task:

```
Task [1] marked as completed.
```

## Notes

- `todos.json` is created automatically if it does not exist.
- If `todos.json` becomes corrupted, the application will start with an empty list and overwrite the file on the next write operation.
