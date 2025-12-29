# In-Memory Store Skill

## Purpose
Provide volatile storage and retrieval operations for todo tasks during application runtime. This skill manages the in-memory data structure that holds all tasks and provides basic CRUD operations without any persistence mechanism.

## Scope (Phase-1)
- Store tasks in memory using appropriate data structures
- Provide create, read, update, delete operations
- Generate unique task identifiers
- Support querying tasks by ID
- Support listing all tasks
- Maintain data integrity within memory

## Key Responsibilities
- Initialize and maintain in-memory task collection
- Assign unique IDs to new tasks
- Store task objects with all properties
- Retrieve individual tasks by ID
- Retrieve all tasks for listing operations
- Update existing task data
- Remove tasks from memory
- Handle ID collisions and uniqueness

## Constraints
- No persistence to disk or database
- All data lost on application exit
- No backup or recovery mechanisms
- No concurrent access handling (single-threaded)
- No data compression or optimization
- Memory usage limited by system RAM

## Integration Points
- Called by task-lifecycle-skill for all data operations
- Provides raw task data to task-display-skill for formatting
- Independent of cli-command-skill and input-validation-skill
- Does not perform validation (relies on lifecycle layer)
