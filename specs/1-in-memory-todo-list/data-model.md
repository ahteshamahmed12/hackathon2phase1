# Data Model: In-Memory To-Do List

**Date**: 2026-01-13

## Entities

### ToDoItem

Represents a single to-do item.

- **id**: `int` (Unique identifier)
- **text**: `str` (Description of the to-do item)
- **completed**: `bool` (True if the item is marked as complete, False otherwise)

**Relationships**: None (all items are part of a single in-memory list).

**Validation Rules**:
- `text` must not be null or empty.

**State Transitions**:
- `completed` can be toggled between `True` and `False`.
