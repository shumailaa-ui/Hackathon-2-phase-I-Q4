# Research: Console Todo Application

## Decision: Python Console Application Architecture
**Rationale**: Chosen a single-file, object-oriented approach with clear separation between UI (command parsing), business logic (todo operations), and data management (in-memory storage). This keeps the application simple for beginners while maintaining clean architecture principles.

**Alternatives considered**:
- Multiple files/modules: Would add complexity for a simple console application
- Functional approach: Would make state management less clear
- Framework-based: Would violate no-external-dependencies constraint

## Decision: In-Memory Data Storage
**Rationale**: Meets the requirement for no persistence while keeping data management simple. Using Python lists and dictionaries provides efficient operations for the required functionality.

**Alternatives considered**:
- File-based storage: Would violate no-persistence requirement
- Database: Would violate no-external-dependencies constraint
- Class-based objects: Chosen for clean data representation

## Decision: Command-Based Interface
**Rationale**: Simple, intuitive interface that works well in console environment. Short commands (a, v, u, d, c) are easy to remember and type.

**Alternatives considered**:
- Menu-based interface: Would require more screen clearing and navigation
- Natural language: Would add complexity without benefit for this use case
- Full-screen interface: Would require external libraries (e.g., curses)

## Decision: Sequential ID Assignment
**Rationale**: Provides simple, predictable IDs that users can reference. Reassigning after deletion maintains clean sequential numbering.

**Alternatives considered**:
- UUIDs: Too complex for simple console app
- Timestamp-based: Less intuitive for user reference
- Keeping gaps: Would confuse users with non-sequential IDs