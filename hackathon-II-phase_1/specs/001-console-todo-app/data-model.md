# Data Model: Console Todo Application

## Entity: Todo Item

**Description**: Represents a single todo task with basic properties

**Fields**:
- `id` (int): Sequential identifier assigned automatically, unique within the session
- `task` (str): Text description of the todo task, non-empty string
- `completed` (bool): Boolean indicating completion status, default False
- `created_at` (str): Timestamp when the todo was created in ISO format

**Validation Rules**:
- `id`: Must be a positive integer, automatically assigned, sequential after deletions
- `task`: Must be a non-empty string after trimming whitespace
- `completed`: Must be a boolean value
- `created_at`: Must be a valid timestamp in YYYY-MM-DD HH:MM:SS format

**State Transitions**:
- `not completed` → `completed`: When user marks todo as complete
- `completed` → `not completed`: When user marks todo as incomplete

## Entity: Todo List

**Description**: Collection of Todo Items stored in memory

**Relationships**:
- Contains 0 or more Todo Items
- Maintains insertion order
- Provides lookup by ID

**Operations**:
- Add new Todo Item
- Retrieve Todo Item by ID
- Update Todo Item properties
- Remove Todo Item by ID
- List all Todo Items
- List only incomplete Todo Items

**Constraints**:
- All IDs must remain unique within the list
- IDs must be sequential after any deletion operations
- List must support all CRUD operations efficiently