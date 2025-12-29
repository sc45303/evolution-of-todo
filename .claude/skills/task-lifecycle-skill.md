# Task Lifecycle Skill

## Purpose
Manage the complete lifecycle of todo tasks including creation, status transitions, updates, and deletion. This skill handles the core business logic for task operations while maintaining data integrity and enforcing lifecycle rules.

## Scope (Phase-1)
- Create new tasks with title and description
- Update task properties (title, description, status)
- Mark tasks as complete or incomplete
- Delete tasks from the system
- Validate task state transitions
- Enforce business rules for task operations

## Key Responsibilities
- Ensure all tasks have valid unique identifiers
- Validate task data before operations
- Maintain task state consistency
- Handle task creation with auto-generated IDs
- Support task modification operations
- Enable task deletion with proper cleanup

## Constraints
- Tasks are transient (in-memory only)
- No persistence across application restarts
- No task history or audit trail
- No undo/redo functionality
- No task dependencies or relationships
- No recurring tasks or scheduling

## Integration Points
- Works with in-memory-store-skill for data operations
- Provides data to task-display-skill for presentation
- Receives validated input from input-validation-skill
- Enforces rules that cli-command-skill relies upon
