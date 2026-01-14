<!--
Sync Impact Report:
- Version change: 1.0.0 -> 2.0.0
- Added Principles:
  - I. Python Command-Line Application
  - II. No External Database
  - III. Mandatory Type Hinting
  - IV. Professional CLI User Interface
  - V. Robust Input Handling
- Removed Principles:
  - I. In-Memory Task Management
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
- Follow-up TODOs:
  - TODO(PROJECT_NAME): Project name needs to be updated.
-->
# New Project Constitution

## Core Principles

### I. Python Command-Line Application
The project is a command-line interface (CLI) application developed in Python. All core functionality must be accessible and controllable through the command line.

### II. No External Database
The application MUST NOT depend on any external database systems (e.g., PostgreSQL, MySQL, MongoDB). Data persistence, if required, must be achieved through in-memory storage or local file-based solutions.

### III. Mandatory Type Hinting
All Python code MUST include type hints for function signatures and variable declarations. This is non-negotiable for improving code clarity, maintainability, and enabling static analysis.

### IV. Professional CLI User Interface
The command-line interface must be designed to be clean, professional, and easily scannable. This includes clear and concise output, well-structured help messages, and a consistent command structure.

### V. Robust Input Handling
The application MUST gracefully handle null, empty, or invalid inputs without crashing. Input validation must be implemented at the boundaries to ensure system stability.

## Governance
All pull requests and reviews must verify compliance with this constitution. Complexity must be justified.

**Version**: 2.0.0 | **Ratified**: 2026-01-13 | **Last Amended**: 2026-01-13
