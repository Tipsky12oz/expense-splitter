# Python Learning Lab | Product Manager Building Technical Skills

A hands-on collection of Python exercises and small applications built while developing technical fluency as a **Product Manager**.

I am learning to turn product ideas into working prototypes, understand implementation trade-offs, and collaborate more effectively with engineering teams. This repository documents the process: writing code, testing real scenarios, fixing mistakes, and improving structure over time.

> **Status:** Learning portfolio. These are educational projects, not production-ready products.

## Projects

### 1. Task Tracker v2.0 — CLI + JSON persistence

**[Source code](a2_10_Build_Task_Tracker_v1.py)** · [Project notes](TASK_TRACKER_README.md)

A small command-line task manager that lets users:
- View, add, complete, and delete tasks.
- Save tasks to `data/tracker_tasks.json` and restore them after restarting.
- Handle invalid menu inputs, out-of-range task numbers, and missing or malformed JSON files.

**Concepts:** functions, loops, lists of dictionaries, file I/O, JSON, exception handling.

### 2. Expense Splitter — CLI calculator

**[Source code](expense_splitter_v2.py)**

Splits a bill between people, including an optional tip percentage. It calculates the total and per-person share and checks for negative values and invalid participant counts.

**Concepts:** functions, numeric input, conditionals, input validation, formatted output.

### 3. Python foundations — practice exercises

The other Python files capture focused exercises on collections, nested data, comprehensions, modules/imports, file operations, and debugging.

## How to run

**Requirements:** Python **3.14+**. The project has no third-party runtime dependencies.

```bash
git clone https://github.com/Tipsky12oz/expense-splitter.git
cd expense-splitter

# Task Tracker
python a2_10_Build_Task_Tracker_v1.py

# Expense Splitter
python expense_splitter_v2.py
```

## Development setup and tests

Install the development dependencies:

```powershell
uv sync --frozen
```

Run the automated tests:

```powershell
uv run --frozen pytest -q
```

Check code quality:

```powershell
uv run --frozen ruff check a2_10_Build_Task_Tracker_v1.py test_points_a3_06_.py
```

Run commands from the repository root so relative paths to `data/` resolve correctly.

## Learning roadmap

- **Completed:** Python fundamentals, structured data, CLI workflows, JSON storage, and basic error handling.
- **Currently improving:** clearer function boundaries, naming, type hints, and automated tests.
- **Future direction:** practical automation, backend/API integrations, and AI-powered prototypes.

## Why this repository exists

My professional focus is **product management, CRM, and data-informed product decisions**. I study programming to become more technically independent: prototype ideas myself, ask better engineering questions, and make better-informed product decisions.

You can follow the progress through the repository's commit history.

## API Collector

Fetches users from JSONPlaceholder, normalizes their data,
and saves the result to `users.json`.

### Run

```powershell
uv run python api_collector.py