import logging
from typing import List, Optional
# from models.todo_item import ToDoItem # Original import
from src.models.todo_item import ToDoItem # Relative import

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ToDoManager:
    def __init__(self):
        self.todos: List[ToDoItem] = []
        self.next_id = 1

    def add_todo(self, text: str, description: str) -> ToDoItem:
        if not text or not text.strip():
            raise ValueError("To-do item text cannot be empty.")
        
        new_item = ToDoItem(id=self.next_id, text=text.strip(), description=description, completed=False)
        self.todos.append(new_item)
        logging.info(f"Added to-do item with ID: {self.next_id}")
        self.next_id += 1
        return new_item

    def get_todo_by_id(self, item_id: int) -> Optional[ToDoItem]:
        for item in self.todos:
            if item.id == item_id:
                return item
        logging.warning(f"To-do item with ID {item_id} not found.")
        return None

    def get_all_todos(self) -> List[ToDoItem]:
        logging.info(f"Retrieving all {len(self.todos)} to-do items.")
        return self.todos

    def update_todo_text(self, item_id: int, text: str) -> bool:
        if not text or not text.strip():
            raise ValueError("Updated text cannot be empty.")
            
        item = self.get_todo_by_id(item_id)
        if item:
            item.text = text.strip()
            logging.info(f"Updated to-do item ID {item_id} text.")
            return True
        return False

    def update_todo_description(self, item_id: int, description: str) -> bool:
        item = self.get_todo_by_id(item_id)
        if item:
            item.description = description
            logging.info(f"Updated to-do item ID {item_id} description.")
            return True
        return False

    def delete_todo(self, item_id: int) -> bool:
        item_to_remove = self.get_todo_by_id(item_id)
        if item_to_remove:
            self.todos.remove(item_to_remove)
            logging.info(f"Deleted to-do item ID {item_id}.")
            return True
        return False

    def mark_complete(self, item_id: int) -> bool:
        item = self.get_todo_by_id(item_id)
        if item:
            item.completed = True
            logging.info(f"Marked to-do item ID {item_id} as complete.")
            return True
        return False

    def mark_incomplete(self, item_id: int) -> bool:
        item = self.get_todo_by_id(item_id)
        if item:
            item.completed = False
            logging.info(f"Marked to-do item ID {item_id} as incomplete.")
            return True
        return False

# Note: The in-memory state resets when the application exits, as per requirements.