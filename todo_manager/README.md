# To-Do List Manager CLI

A simple command-line interface for managing your daily tasks.

## Features

- Add new tasks
- List all tasks or only pending tasks
- Mark tasks as completed
- Delete tasks
- Persistent storage using JSON

## Usage

```bash
# Add a new task
python todo.py add "Buy groceries"

# List all tasks
python todo.py list

# List only pending tasks
python todo.py list pending

# Mark a task as completed
python todo.py complete 1

# Delete a task
python todo.py delete 2

# Show help
python todo.py help
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)
