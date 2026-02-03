#!/usr/bin/env python3
"""Test script to verify all functionality of the TodoApp."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.todo_app import TodoApp


def test_all_functionality():
    """Test all functionality of the TodoApp."""
    print("Testing all TodoApp functionality...")

    app = TodoApp()

    # Test 1: Add todos
    print("\n1. Testing ADD functionality:")
    app.add_todo("Buy groceries")
    app.add_todo("Walk the dog")
    app.add_todo("Finish report")
    print(f"   Todos count: {len(app.todos)}")

    # Test 2: View all todos
    print("\n2. Testing VIEW ALL functionality:")
    app.view_todos(show_completed=True)

    # Test 3: Mark as complete
    print("\n3. Testing MARK COMPLETE functionality:")
    app.mark_completed(1, True)
    app.mark_completed(3, True)

    # Test 4: View incomplete only
    print("\n4. Testing VIEW INCOMPLETE functionality:")
    app.view_todos(show_completed=False)

    # Test 5: Update a todo
    print("\n5. Testing UPDATE functionality:")
    app.update_todo(2, "Walk the cat instead")

    # Test 6: View all again to see changes
    print("\n6. Testing VIEW ALL after updates:")
    app.view_todos(show_completed=True)

    # Test 7: Delete a todo
    print("\n7. Testing DELETE functionality:")
    app.delete_todo(2)

    # Test 8: Final view
    print("\n8. Final view after deletion:")
    app.view_todos(show_completed=True)

    print(f"\n   Final todos count: {len(app.todos)}")
    print("   Final todos IDs:", [t['id'] for t in app.todos])

    print("\n[SUCCESS] All functionality tested successfully!")


if __name__ == "__main__":
    test_all_functionality()