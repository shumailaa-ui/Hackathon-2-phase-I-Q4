#!/usr/bin/env python3
"""
Demonstration script for the TodoApp showing basic functionality.
"""

from src.todo_app import TodoApp


def demo():
    """Demonstrate the TodoApp functionality."""
    print("=== Todo Application Demo ===\n")

    # Create an instance of the app
    app = TodoApp()

    # Add some todos
    print("Adding todos...")
    app.add_todo("Buy groceries")
    app.add_todo("Walk the dog")
    app.add_todo("Finish project documentation")

    # View all todos
    print("\nViewing all todos:")
    app.view_todos()

    # Mark one as completed
    print("\nMarking todo #1 as completed...")
    app.mark_completed(1)

    # View all todos again
    print("\nViewing all todos after marking #1 as completed:")
    app.view_todos()

    # View only incomplete todos
    print("\nViewing only incomplete todos:")
    app.view_todos(show_completed=False)

    # Update a todo
    print("\nUpdating todo #2...")
    app.update_todo(2, "Walk the cat instead")

    # View todos again
    print("\nViewing all todos after update:")
    app.view_todos()

    # Delete a todo
    print("\nDeleting todo #3...")
    app.delete_todo(3)

    # Final view
    print("\nFinal view of todos:")
    app.view_todos()


if __name__ == "__main__":
    demo()