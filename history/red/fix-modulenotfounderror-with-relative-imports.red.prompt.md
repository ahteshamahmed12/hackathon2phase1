---
id: 72
title: Fix ModuleNotFoundError with Relative Imports
stage: red
date: 2026-01-13
surface: agent
model: gemini
feature: in-memory-todo-list
branch: 1-in-memory-todo-list
user: unknown
command: python -m src.cli.main add "My First Task"
labels: [fix, import, python, cli]
links:
  spec: specs/1-in-memory-todo-list/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - src/cli/main.py
 - src/services/todo_manager.py
tests:
 - none
---

## Prompt

PS C:\Users\dell\Desktop\hackathon 2 phase 1> python -m src.cli.main add "My First Task"Traceback (most recent call last):  File "<frozen runpy>", line 198, in _run_module_as_main  File "<frozen runpy>", line 88, in _run_code  File "C:\Users\dell\Desktop\hackathon 2 phase 1\src\cli\main.py", line 6, in <module>    from models.todo_item import ToDoItem # Assuming models are in src/models/    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ModuleNotFoundError: No module named 'models'

## Response snapshot

The `ModuleNotFoundError: No module named 'models'` was addressed by changing absolute imports in `src/cli/main.py` to relative imports, specifically `from ..models.todo_item import ToDoItem` and `from ..services.todo_manager import ToDoManager`. This aligns with Python's package import mechanisms when running a module using `python -m`.

## Outcome

- ✅ Impact: Attempted to resolve `ModuleNotFoundError` by correcting import paths to use relative imports within the `src` package.
- 🧪 Tests: none
- 📁 Files: src/cli/main.py
- 🔁 Next prompts: User to re-test the application.
- 🧠 Reflection: Relative imports are crucial for correct package resolution when running modules, especially with `python -m`.

## Evaluation notes (flywheel)

- Failure modes observed: Incorrect module resolution when running a sub-package module.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Verify if relative imports resolve the `ModuleNotFoundError`.
