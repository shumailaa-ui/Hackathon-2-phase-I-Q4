# Implementation Tasks: Console Todo Application

**Feature**: Console Todo Application (Phase I)
**Branch**: 001-console-todo-app
**Generated from**: spec.md, plan.md, data-model.md, quickstart.md, contracts/console-api.md

## Phase 1: Setup

Initialize the project structure and create basic files.

- [x] T001 Create phase-I directory structure with src/, tests/, and documentation files
- [x] T002 [P] Create src/todo_app.py with basic file structure and imports
- [x] T003 [P] Create requirements.txt with no external dependencies noted
- [x] T004 [P] Create README.md with project overview and setup instructions
- [x] T005 [P] Create run.sh shell script for Unix execution
- [x] T006 [P] Create run.bat batch script for Windows execution
- [x] T007 Create phase-I/tests/ directory for test files

## Phase 2: Foundational Components

Create the core TodoApp class and basic data structures that will be used by all user stories.

- [x] T008 Create TodoApp class with empty todos list and next_id counter
- [x] T009 [P] Implement get_current_time() method for timestamp generation
- [x] T010 [P] Implement find_todo_by_id() method for todo retrieval
- [x] T011 [P] Implement reassign_ids() method for maintaining sequential IDs after deletion
- [x] T012 Create basic __init__ method initializing empty todos list and ID counter

## Phase 3: User Story 1 - Add and Manage Todos (P1)

Implement the core functionality for adding, viewing, updating, deleting, and marking todos as complete.

### Story Goal
Users can add new todos, view their list, update tasks, mark them as complete, and remove completed tasks.

### Independent Test Criteria
Application can be fully tested by adding todos, viewing them, updating them, marking them complete, and deleting them, delivering complete task management functionality.

### Implementation Tasks

- [x] T013 [US1] Implement add_todo() method with task validation and ID assignment
- [x] T014 [US1] Implement view_todos() method to display all todos with ID, status, and task
- [x] T015 [US1] Implement update_todo() method with validation and update logic
- [x] T016 [US1] Implement delete_todo() method with ID validation and reassignment logic
- [x] T017 [US1] Implement mark_completed() method to toggle completion status
- [x] T018 [US1] Add basic Todo item data structure with id, task, completed, created_at fields

## Phase 4: User Story 2 - Filter and View Todos (P2)

Implement functionality to view only incomplete todos.

### Story Goal
Users can focus on incomplete tasks only by viewing just the todos that aren't yet completed.

### Independent Test Criteria
Application can be tested by adding mixed completed/incomplete todos and viewing only the incomplete ones separately.

### Implementation Tasks

- [x] T019 [US2] Enhance view_todos() method to accept show_completed parameter for filtering
- [x] T020 [US2] Add command parsing support for 'vi' (view incomplete) command

## Phase 5: User Story 3 - Interactive Command Interface (P3)

Implement the command parsing and user interaction interface.

### Story Goal
Users can interact with the application through a simple command interface that provides feedback and help when needed.

### Independent Test Criteria
Application can be tested by using various commands and verifying appropriate feedback is provided.

### Implementation Tasks

- [x] T021 [US3] Implement parse_command() function to handle different command formats
- [x] T022 [US3] Implement print_menu() function to display available commands
- [x] T023 [US3] Create main() function with infinite loop for command processing
- [x] T024 [US3] Add command handlers for 'a' (add), 'v' (view), 'u' (update), 'd' (delete), 'c' (complete), 'i' (incomplete)
- [x] T025 [US3] Add command handlers for 'h'/'?' (help) and 'q'/'quit'/'exit' (quit)
- [x] T026 [US3] Implement proper error handling for invalid commands and malformed inputs

## Phase 6: Error Handling and Validation

Implement proper validation and error handling for all operations.

### Implementation Tasks

- [x] T027 Add validation for empty task input in add_todo() and update_todo() methods
- [x] T028 Add validation for non-existent todo IDs in update, delete, and mark operations
- [x] T029 Add proper error messages for all validation failures
- [x] T030 Add validation for numeric ID inputs in commands that require IDs

## Phase 7: Testing

Create tests to verify all functionality works correctly.

- [x] T031 Create test_todo_app.py with basic test structure
- [x] T032 [P] Create test for add_todo functionality
- [x] T033 [P] Create test for view_todos functionality
- [x] T034 [P] Create test for update_todo functionality
- [x] T035 [P] Create test for delete_todo functionality
- [x] T036 [P] Create test for mark_completed functionality
- [x] T037 [P] Create test for ID reassignment after deletion
- [x] T038 [P] Create test for view incomplete only functionality
- [x] T039 [P] Create integration test covering all operations

## Phase 8: Polish & Cross-Cutting Concerns

Final touches, documentation, and cross-cutting functionality.

- [x] T040 Add comprehensive docstrings to all classes and methods
- [x] T041 Create demo.py with example usage demonstrating all features
- [x] T042 Update README.md with detailed usage instructions and examples
- [x] T043 Add proper exception handling for keyboard interrupts and EOF errors
- [x] T044 Optimize code for readability and maintainability
- [x] T045 Test all commands with the actual application to verify functionality
- [x] T046 Verify all acceptance scenarios from user stories work correctly
- [x] T047 Update run scripts with proper error handling and feedback

## Dependencies

- User Story 2 (Filter and View) depends on User Story 1 (Add and Manage) - needs the view_todos functionality
- User Story 3 (Interactive Command Interface) depends on User Story 1 and 2 - needs all the core functionality
- Testing phase depends on all previous phases being completed

## Parallel Execution Examples

Per User Story:

**User Story 1**:
- T013 (add_todo) and T014 (view_todos) can run in parallel
- T015 (update_todo) and T016 (delete_todo) can run in parallel
- T017 (mark_completed) can run after T013

**User Story 2**:
- T019 and T020 can run in parallel after T014 is completed

**User Story 3**:
- T021, T022, T023 can run in parallel
- T024, T025, T026 can run in parallel after T021-T023

## Implementation Strategy

**MVP First**: Implement the most basic version of User Story 1 with core add/view/delete functionality, then expand to full functionality.

**Incremental Delivery**:
- Phase 1-2: Basic project structure and foundation
- Phase 3: Core functionality (MVP)
- Phase 4-5: Enhanced features and UI
- Phase 6-8: Quality and polish

This approach ensures that the essential functionality is working early, then iteratively adds features and polish.