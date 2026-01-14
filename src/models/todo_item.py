from dataclasses import dataclass

@dataclass
class ToDoItem:
    id: int
    text: str
    description: str
    completed: bool = False