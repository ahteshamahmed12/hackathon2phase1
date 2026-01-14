import sys
import logging
from typing import List, Optional

from src.models.todo_item import ToDoItem
from src.services.todo_manager import ToDoManager

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class CLIHandler:
    def __init__(self):
        self.todo_service = ToDoManager()

    def add_todo(self):
        try:
            text = input("Enter the text for the new to-do item: ")
            description = input("Enter the description for the new to-do item: ")
            item = self.todo_service.add_todo(text, description)
            print(f"Added to-do item {item.id}: \"{item.text}\"")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def view_all_todos(self):
        todos = self.todo_service.get_all_todos()
        if not todos:
            print("No to-do items yet!")
            return
        print("--- To-Do List ---")
        for item in todos:
            status = "[X]" if item.completed else "[ ]"
            print(f"{item.id}. {status} {item.text} - {item.description}")
        print("------------------")

    def update_todo_text(self):
        try:
            item_id = int(input("Enter the ID of the item to update: "))
            text = input("Enter the new text for the to-do item: ")
            if self.todo_service.update_todo_text(item_id, text):
                print(f"Updated to-do item {item_id}.")
            else:
                print(f"Error: To-do item with ID {item_id} not found.", file=sys.stderr)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
        except Exception as e:
            print(f"An unexpected error occurred: {e}", file=sys.stderr)

    def update_todo_description(self):
        try:
            item_id = int(input("Enter the ID of the item to update: "))
            description = input("Enter the new description for the to-do item: ")
            if self.todo_service.update_todo_description(item_id, description):
                print(f"Updated to-do item {item_id} description.")
            else:
                print(f"Error: To-do item with ID {item_id} not found.", file=sys.stderr)
        except ValueError:
            print("Invalid ID. Please enter a number.", file=sys.stderr)

    def delete_todo(self):
        try:
            item_id = int(input("Enter the ID of the item to delete: "))
            if self.todo_service.delete_todo(item_id):
                print(f"Deleted to-do item {item_id}.")
            else:
                print(f"Error: To-do item with ID {item_id} not found.", file=sys.stderr)
        except ValueError:
            print("Invalid ID. Please enter a number.", file=sys.stderr)

    def mark_complete(self):
        try:
            item_id = int(input("Enter the ID of the item to mark as complete: "))
            if self.todo_service.mark_complete(item_id):
                print(f"Marked to-do item {item_id} as complete.")
            else:
                print(f"Error: To-do item with ID {item_id} not found.", file=sys.stderr)
        except ValueError:
            print("Invalid ID. Please enter a number.", file=sys.stderr)

    def mark_incomplete(self):
        try:
            item_id = int(input("Enter the ID of the item to mark as incomplete: "))
            if self.todo_service.mark_incomplete(item_id):
                print(f"Marked to-do item {item_id} as incomplete.")
            else:
                print(f"Error: To-do item with ID {item_id} not found.", file=sys.stderr)
        except ValueError:
            print("Invalid ID. Please enter a number.", file=sys.stderr)

def main():
    handler = CLIHandler()

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add a new to-do item")
        print("2. View all to-do items")
        print("3. Update an existing to-do item's text")
        print("4. Update an existing to-do item's description")
        print("5. Delete a to-do item")
        print("6. Mark a to-do item as complete")
        print("7. Mark a to-do item as incomplete")
        print("8. Exit")
        
        choice = input("Enter the number of your choice: ")

        if choice == "1":
            handler.add_todo()
        elif choice == "2":
            handler.view_all_todos()
        elif choice == "3":
            handler.update_todo_text()
        elif choice == "4":
            handler.update_todo_description()
        elif choice == "5":
            handler.delete_todo()
        elif choice == "6":
            handler.mark_complete()
        elif choice == "7":
            handler.mark_incomplete()
        elif choice == "8":
            print("Exiting the To-Do List application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")

if __name__ == "__main__":
    main()