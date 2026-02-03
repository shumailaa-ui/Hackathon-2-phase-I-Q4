# Console API Contract: Todo Application

## Overview
This document describes the console interface contract for the todo application. While not a traditional API, the command structure and responses follow consistent patterns that can be treated as an API contract.

## Command Interface

### Add Todo Command
- **Command**: `a <task_text>` or `add <task_text>`
- **Input**: Task description as string
- **Response**: Confirmation message with assigned ID
- **Example**:
  - Input: `a Buy groceries`
  - Output: `[OK] Added todo #1: Buy groceries`
- **Error Conditions**: Empty task text → Error message

### View Todos Command
- **Command**: `v` or `view`
- **Input**: None
- **Response**: List of all todos with ID, status, and task
- **Example**:
  - Input: `v`
  - Output: Formatted list of todos with checkboxes
- **Error Conditions**: No todos → "No todos available."

### View Incomplete Todos Command
- **Command**: `vi` or `view_incomplete`
- **Input**: None
- **Response**: List of incomplete todos only
- **Example**:
  - Input: `vi`
  - Output: Formatted list of incomplete todos
- **Error Conditions**: No incomplete todos → "No todos available."

### Update Todo Command
- **Command**: `u <id> <new_task_text>` or `update <id> <new_task_text>`
- **Input**: Todo ID and new task description
- **Response**: Confirmation of update
- **Example**:
  - Input: `u 1 Buy milk instead`
  - Output: `[OK] Updated todo #1: 'Buy groceries' -> 'Buy milk instead'`
- **Error Conditions**: Invalid ID or empty task → Error message

### Delete Todo Command
- **Command**: `d <id>` or `delete <id>`
- **Input**: Todo ID
- **Response**: Confirmation of deletion
- **Example**:
  - Input: `d 1`
  - Output: `[OK] Deleted todo #1: Buy groceries`
- **Error Conditions**: Invalid ID → Error message

### Mark Complete Command
- **Command**: `c <id>` or `complete <id>` or `mark_complete <id>`
- **Input**: Todo ID
- **Response**: Confirmation of completion status change
- **Example**:
  - Input: `c 1`
  - Output: `[OK] Marked todo #1 as completed: Buy groceries`
- **Error Conditions**: Invalid ID → Error message

### Mark Incomplete Command
- **Command**: `i <id>` or `incomplete <id>` or `mark_incomplete <id>`
- **Input**: Todo ID
- **Response**: Confirmation of completion status change
- **Example**:
  - Input: `i 1`
  - Output: `[OK] Marked todo #1 as not completed: Buy groceries`
- **Error Conditions**: Invalid ID → Error message

### Help Command
- **Command**: `h` or `?` or `help`
- **Input**: None
- **Response**: Display of available commands
- **Example**:
  - Input: `h`
  - Output: Help menu with command descriptions

### Quit Command
- **Command**: `q` or `quit` or `exit`
- **Input**: None
- **Response**: Application termination
- **Example**:
  - Input: `q`
  - Output: "Goodbye!"

## Data Models

### Todo Item
```
{
  "id": integer,
  "task": string,
  "completed": boolean,
  "created_at": string (ISO format timestamp)
}
```

### Response Format
All commands return structured text responses following the pattern:
- Success: `[OK] <descriptive message>`
- Error: `Error: <error description>`

## Error Handling
- Invalid commands: "Unknown command: <command>. Type 'h' for help."
- Invalid IDs: "Error: Todo with ID <id> not found!"
- Empty tasks: "Error: Task cannot be empty!"
- Malformed commands: Appropriate error messages based on context