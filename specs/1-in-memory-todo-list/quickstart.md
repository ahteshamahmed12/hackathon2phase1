# Quickstart: In-Memory To-Do List

**Date**: 2026-01-13

## Introduction

This guide provides instructions on how to run the In-Memory To-Do List CLI application.

## Prerequisites

- Python 3.11+ installed on your system.

## Installation

1. **Clone the repository** (if not already done).
2. **Navigate to the project directory** in your terminal.

## Running the Application

The To-Do list application is designed to be run from the command line. Execute the main Python script (e.g., `main.py` or `cli.py` located in `src/`) with arguments for desired actions.

**Example Usage**:

- **Add a new to-do item**:
  ```bash
  python src/main.py add "Buy groceries"
  ```

- **View all to-do items**:
  ```bash
  python src/main.py view all
  ```

- **Mark a to-do item as complete**:
  ```bash
  python src/main.py complete <item_id>
  ```
  (Replace `<item_id>` with the ID of the to-do item)

- **Update a to-do item's text**:
  ```bash
  python src/main.py update <item_id> "Updated task description"
  ```
  (Replace `<item_id>` with the ID of the to-do item)

- **Delete a to-do item**:
  ```bash
  python src/main.py delete <item_id>
  ```
  (Replace `<item_id>` with the ID of the to-do item)

- **Mark a to-do item as incomplete**:
  ```bash
  python src/main.py incomplete <item_id>
  ```
  (Replace `<item_id>` with the ID of the to-do item)

- **Get help**:
  ```bash
  python src/main.py --help
  ```

**Note**: The application state is managed in memory and will reset upon exiting the application.
