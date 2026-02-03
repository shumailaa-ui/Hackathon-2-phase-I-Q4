# Quickstart: Console Todo Application

## Getting Started

### Prerequisites
- Python 3.13 or higher
- No external dependencies required

### Installation
1. Clone or download the repository
2. Navigate to the `phase-I` directory
3. No installation needed - pure Python standard library

### Running the Application
```bash
# Method 1: Direct Python execution
python src/todo_app.py

# Method 2: Using the run script (Unix)
./run.sh

# Method 3: Using the run script (Windows)
run.bat
```

## Basic Usage

### Available Commands
- `a <task>` - Add a new todo (e.g., `a Buy groceries`)
- `v` - View all todos with status
- `vi` - View only incomplete todos
- `u <id> <new_task>` - Update a todo (e.g., `u 1 Buy milk instead`)
- `d <id>` - Delete a todo (e.g., `d 1`)
- `c <id>` - Mark todo as complete (e.g., `c 1`)
- `i <id>` - Mark todo as incomplete (e.g., `i 1`)
- `h` or `?` - Show help menu
- `q` or `exit` - Quit the application

### Example Session
```
Enter command: a Buy groceries
[OK] Added todo #1: Buy groceries

Enter command: a Walk the dog
[OK] Added todo #2: Walk the dog

Enter command: v
Your Todos:
--------------------------------------------------
 1 [ ] Buy groceries
 2 [ ] Walk the dog
--------------------------------------------------

Enter command: c 1
[OK] Marked todo #1 as completed: Buy groceries

Enter command: vi
Your Todos:
--------------------------------------------------
 2 [ ] Walk the dog
--------------------------------------------------

Enter command: q
Goodbye!
```

## Development

### File Structure
- `src/todo_app.py` - Main application with TodoApp class
- `tests/test_todo_app.py` - Functional tests
- `demo.py` - Demonstration script
- `README.md` - Complete documentation

### Extending Functionality
The application is designed with clean separation of concerns:
- UI/Command parsing in main loop
- Business logic in TodoApp class
- Data operations in TodoApp methods
- Easy to extend with new functionality while maintaining architecture