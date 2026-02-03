#!/usr/bin/env python3
"""
Simple test script for the TodoApp to verify basic functionality.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.todo_app import TodoApp


def test_basic_functionality():
    """Test basic functionality of the TodoApp."""
    print("Testing TodoApp functionality...")

    app = TodoApp()

    # Test adding todos
    print("\n1. Testing add_todo functionality:")
    app.add_todo("Test task 1")
    app.add_todo("Test task 2")
    assert len(app.todos) == 2
    print("[OK] Successfully added 2 todos")

    # Test viewing todos
    print("\n2. Testing view_todos functionality:")
    app.view_todos()
    print("[OK] Todos displayed successfully")

    # Test marking as completed
    print("\n3. Testing mark_completed functionality:")
    app.mark_completed(1, True)
    assert app.todos[0]['completed'] == True
    print("[OK] Successfully marked todo 1 as completed")

    # Test updating todo
    print("\n4. Testing update_todo functionality:")
    app.update_todo(2, "Updated test task 2")
    assert app.todos[1]['task'] == "Updated test task 2"
    print("[OK] Successfully updated todo 2")

    # Test deleting todo
    print("\n5. Testing delete_todo functionality:")
    app.delete_todo(1)
    assert len(app.todos) == 1
    assert app.todos[0]['id'] == 1  # IDs should be reassigned
    print("[OK] Successfully deleted todo 1 and reassigned IDs")

    print("\n[SUCCESS] All tests passed! TodoApp is working correctly.")


if __name__ == "__main__":
    test_basic_functionality()