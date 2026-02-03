# Phase I: In-Memory Python Console Todo Application

## Overview
This is the first phase of the Multi-Phase Todo Application. It implements a console-based todo application with in-memory storage that supports all required features without any external dependencies.

## Features Implemented
- ✅ Add todo
- ✅ View todos (all or incomplete only)
- ✅ Update todo
- ✅ Delete todo
- ✅ Mark todo as completed/incompleted

## Requirements Met
- ✅ Language: Python
- ✅ Type: Console-based application
- ✅ Data storage: In-memory only (no files, no database)
- ✅ Data resets on program restart
- ✅ No external libraries (uses only Python standard library)
- ✅ Control flow, functions, lists/dictionaries
- ✅ User input validation
- ✅ Readable console output

## How to Run
```bash
cd phase-I/src
python todo_app.py
```

## Commands Available
- `a <task>` - Add a new todo item
- `v` - View all todos
- `vi` - View only incomplete todos
- `u <id> <new_task>` - Update a todo item
- `d <id>` - Delete a todo item
- `c <id>` - Mark todo as completed
- `i <id>` - Mark todo as incompleted
- `h` or `?` - Show help menu
- `q` or `exit` - Quit the application

## Example Usage
```
Enter command: a Buy groceries
✓ Added todo #1: Buy groceries

Enter command: v
Your Todos:
--------------------------------------------------
 1 [ ] Buy groceries
--------------------------------------------------

Enter command: c 1
✓ Marked todo #1 as completed: Buy groceries

Enter command: vi
No todos available.

Enter command: q
Goodbye!
```

## Architecture
- Single Python file implementation
- Object-oriented design with TodoApp class
- In-memory data storage using Python lists and dictionaries
- Command parsing for user interaction
- Error handling for invalid inputs