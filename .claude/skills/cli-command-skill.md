# CLI Command Skill

## Purpose
Handle command-line interface interactions by parsing user commands, routing them to appropriate handlers, and coordinating the flow between input, processing, and output. This skill serves as the primary interface layer between the user and the application logic.

## Scope (Phase-1)
- Parse command-line arguments and options
- Route commands to appropriate task operations
- Coordinate input validation and task operations
- Handle command execution flow
- Manage error reporting for invalid commands
- Support basic command structure (add, list, update, delete, complete)

## Key Responsibilities
- Accept and parse user input from command line
- Identify command type and extract parameters
- Invoke input validation before processing
- Call task lifecycle operations with validated data
- Format and display responses using output formatters
- Handle command-level error cases gracefully

## Constraints
- Interactive CLI only (no GUI or web interface)
- Single command execution per invocation
- No command history or autocomplete
- No batch command processing
- No configuration files or command aliases
- Synchronous command execution only

## Integration Points
- Receives raw user input from command line
- Delegates validation to input-validation-skill
- Calls task-lifecycle-skill for business operations
- Uses task-display-skill for formatting output
- Coordinates with in-memory-store-skill indirectly through task lifecycle
