#!/usr/bin/env python3
"""
Phase I: In-Memory Python Console Todo Application

Features:
- Add todo
- View todos
- Update todo
- Delete todo
- Mark todo as completed

Data storage: In-memory only (no files, no database)
Data resets on program restart
"""

import sys
from typing import Dict, List, Optional


class TodoApp:
    """In-memory todo application class."""

    def __init__(self):
        """Initialize the todo application with an empty list."""
        self.todos: List[Dict] = []
        self.next_id: int = 1

    def add_todo(self, task: str) -> None:
        """Add a new todo item."""
        if not task.strip():
            print("Error: Task cannot be empty!")
            return

        todo = {
            'id': self.next_id,
            'task': task.strip(),
            'completed': False,
            'created_at': self.get_current_time()
        }
        self.todos.append(todo)
        print(f"[OK] Added todo #{self.next_id}: {task}")
        self.next_id += 1

    def view_todos(self, show_completed: bool = True) -> None:
        """View all todos or only incomplete ones."""
        if not self.todos:
            print("No todos available.")
            return

        print("\nYour Todos:")
        print("-" * 50)

        for todo in self.todos:
            if not show_completed and todo['completed']:
                continue

            status = "[x]" if todo['completed'] else "[ ]"
            print(f"{todo['id']:2d} {status} {todo['task']}")

        print("-" * 50)

    def update_todo(self, todo_id: int, new_task: str) -> None:
        """Update a todo item."""
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            print(f"Error: Todo with ID {todo_id} not found!")
            return

        if not new_task.strip():
            print("Error: Task cannot be empty!")
            return

        old_task = todo['task']
        todo['task'] = new_task.strip()
        print(f"[OK] Updated todo #{todo_id}: '{old_task}' -> '{new_task}'")

    def delete_todo(self, todo_id: int) -> None:
        """Delete a todo item."""
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            print(f"Error: Todo with ID {todo_id} not found!")
            return

        self.todos.remove(todo)
        print(f"[OK] Deleted todo #{todo_id}: {todo['task']}")

        # Adjust IDs after deletion to keep them sequential
        self.reassign_ids()

    def mark_completed(self, todo_id: int, completed: bool = True) -> None:
        """Mark a todo as completed or not completed."""
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            print(f"Error: Todo with ID {todo_id} not found!")
            return

        status = "completed" if completed else "not completed"
        todo['completed'] = completed
        print(f"[OK] Marked todo #{todo_id} as {status}: {todo['task']}")

    def find_todo_by_id(self, todo_id: int) -> Optional[Dict]:
        """Find a todo by its ID."""
        for todo in self.todos:
            if todo['id'] == todo_id:
                return todo
        return None

    def reassign_ids(self) -> None:
        """Reassign sequential IDs after deletion."""
        for i, todo in enumerate(self.todos, 1):
            todo['id'] = i
        self.next_id = len(self.todos) + 1

    def get_current_time(self) -> str:
        """Get current time as string for timestamp."""
        import datetime
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def print_menu() -> None:
    """Print the menu of available commands."""
    print("\n" + "="*50)
    print("TODO APPLICATION - Phase I")
    print("="*50)
    print("Commands:")
    print("  1. Add Todo          - a <task>")
    print("  2. View Todos        - v (all) or vi (incomplete only)")
    print("  3. Update Todo       - u <id> <new_task>")
    print("  4. Delete Todo       - d <id>")
    print("  5. Mark Complete     - c <id>")
    print("  6. Mark Incomplete   - i <id>")
    print("  7. Help              - h or ?")
    print("  8. Quit              - q or exit")
    print("="*50)


def parse_command(user_input: str) -> tuple:
    """Parse user command and return command and arguments."""
    parts = user_input.strip().split(' ', 1)
    command = parts[0].lower()

    if len(parts) > 1:
        args = parts[1]
        # Special handling for update command which might have multiple spaces in task
        if command in ['u', 'update'] and len(parts) > 1:
            # Split on first space after the ID
            arg_parts = parts[1].split(' ', 1)
            if len(arg_parts) == 2:
                try:
                    id_arg = int(arg_parts[0])
                    task_arg = arg_parts[1]
                    return command, (id_arg, task_arg)
                except ValueError:
                    # If can't convert first part to int, treat as error
                    return command, (None, parts[1])
        else:
            return command, args
    else:
        return command, ""


def main():
    """Main function to run the todo application."""
    app = TodoApp()

    print("Welcome to the Todo Application - Phase I")
    print("Type 'h' or '?' for help")

    while True:
        try:
            user_input = input("\nEnter command: ").strip()

            if not user_input:
                continue

            command, args = parse_command(user_input)

            if command in ['q', 'quit', 'exit']:
                print("Goodbye!")
                break
            elif command in ['h', '?', 'help']:
                print_menu()
            elif command in ['a', 'add']:
                app.add_todo(args)
            elif command in ['v', 'view']:
                app.view_todos(show_completed=True)
            elif command in ['vi', 'view_incomplete']:
                app.view_todos(show_completed=False)
            elif command in ['u', 'update'] and isinstance(args, tuple):
                if args[0] is not None:
                    app.update_todo(args[0], args[1])
                else:
                    print("Error: Invalid ID format. Use: u <id> <new_task>")
            elif command in ['d', 'delete'] and isinstance(args, str):
                try:
                    todo_id = int(args)
                    app.delete_todo(todo_id)
                except ValueError:
                    print("Error: Please provide a valid ID. Use: d <id>")
            elif command in ['c', 'complete', 'mark_complete'] and isinstance(args, str):
                try:
                    todo_id = int(args)
                    app.mark_completed(todo_id, True)
                except ValueError:
                    print("Error: Please provide a valid ID. Use: c <id>")
            elif command in ['i', 'incomplete', 'mark_incomplete'] and isinstance(args, str):
                try:
                    todo_id = int(args)
                    app.mark_completed(todo_id, False)
                except ValueError:
                    print("Error: Please provide a valid ID. Use: i <id>")
            else:
                print(f"Unknown command: {command}. Type 'h' for help.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()