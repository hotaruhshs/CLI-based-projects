#!/usr/bin/env python3
"""
Simple To-Do List Manager CLI
A command-line application to manage your daily tasks.
"""

import json
import os
import sys
from datetime import datetime

class TodoManager:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def save_tasks(self):
        """Save tasks to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, description):
        """Add a new task."""
        task = {
            'id': len(self.tasks) + 1,
            'description': description,
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✓ Task added: {description}")

    def list_tasks(self, show_all=True):
        """List all tasks or only pending tasks."""
        if not self.tasks:
            print("No tasks found.")
            return

        print("\n" + "=" * 60)
        print("TO-DO LIST")
        print("=" * 60)
        
        for task in self.tasks:
            if show_all or not task['completed']:
                status = "✓" if task['completed'] else "○"
                print(f"{status} [{task['id']}] {task['description']}")
                print(f"   Created: {task['created_at']}")
        print("=" * 60 + "\n")

    def complete_task(self, task_id):
        """Mark a task as completed."""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                self.save_tasks()
                print(f"✓ Task {task_id} marked as completed!")
                return
        print(f"✗ Task {task_id} not found.")

    def delete_task(self, task_id):
        """Delete a task."""
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                deleted_task = self.tasks.pop(i)
                # Renumber remaining tasks
                for j, t in enumerate(self.tasks):
                    t['id'] = j + 1
                self.save_tasks()
                print(f"✓ Task deleted: {deleted_task['description']}")
                return
        print(f"✗ Task {task_id} not found.")

def print_help():
    """Print help message."""
    help_text = """
To-Do List Manager - Command Line Interface

Usage:
    python todo.py add <description>     Add a new task
    python todo.py list                  List all tasks
    python todo.py list pending          List only pending tasks
    python todo.py complete <id>         Mark a task as completed
    python todo.py delete <id>           Delete a task
    python todo.py help                  Show this help message

Examples:
    python todo.py add "Buy groceries"
    python todo.py complete 1
    python todo.py delete 2
    """
    print(help_text)

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    manager = TodoManager()
    command = sys.argv[1].lower()

    if command == 'add':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a task description.")
            return
        description = ' '.join(sys.argv[2:])
        manager.add_task(description)

    elif command == 'list':
        show_all = True if len(sys.argv) < 3 or sys.argv[2] != 'pending' else False
        manager.list_tasks(show_all=show_all if sys.argv[2:] else True)

    elif command == 'complete':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a task ID.")
            return
        try:
            task_id = int(sys.argv[2])
            manager.complete_task(task_id)
        except ValueError:
            print("✗ Error: Task ID must be a number.")

    elif command == 'delete':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a task ID.")
            return
        try:
            task_id = int(sys.argv[2])
            manager.delete_task(task_id)
        except ValueError:
            print("✗ Error: Task ID must be a number.")

    elif command == 'help':
        print_help()

    else:
        print(f"✗ Unknown command: {command}")
        print_help()

if __name__ == '__main__':
    main()
