# Input Validation Skill

## Purpose
Validate all user input before it reaches business logic, ensuring data integrity and preventing invalid operations. This skill acts as a defensive layer that catches errors early and provides clear feedback to users about input problems.

## Scope (Phase-1)
- Validate command structure and syntax
- Validate task IDs (format and existence)
- Validate task titles (presence and length)
- Validate task descriptions (length limits)
- Validate status values
- Provide clear error messages for validation failures

## Key Responsibilities
- Check required fields are present
- Verify data types and formats
- Enforce length constraints
- Validate ID references exist in store
- Validate enum values (status codes)
- Return structured validation results
- Generate user-friendly error messages

## Constraints
- Simple validation rules only
- No complex business logic validation
- No cross-field validation beyond basic checks
- No regex or pattern matching complexity
- No internationalization of error messages
- English-only validation messages

## Integration Points
- Called by cli-command-skill before processing commands
- Works independently of task-lifecycle-skill
- May query in-memory-store-skill to verify ID existence
- Validation results used by cli-command-skill for error handling
- Does not interact with task-display-skill directly
