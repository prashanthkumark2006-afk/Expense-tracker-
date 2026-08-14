# Expense Tracker

A simple command-line expense tracker written in pure Python (no external
dependencies). Expenses are stored locally in `data/expenses.json`, so your
data persists between runs.

## Features

- Add expenses with amount, category, description, and date
- View all expenses in a formatted table
- Filter expenses by category or date range
- Category-wise spending summary
- Monthly summary (total + per-category breakdown)
- Delete an expense by ID
- Export all expenses to CSV
- Unit tests included

## Project structure

```
expense_tracker/
├── main.py          # Entry point - run this
├── cli.py           # Menu-driven command-line interface
├── tracker.py        # Core business logic (add/delete/filter/summarize)
├── storage.py         # JSON file persistence
├── models.py           # Expense data model
├── test_tracker.py      # Unit tests
├── data/
│   └── expenses.json     # Auto-created on first run
└── requirements.txt
```

## Requirements

Python 3.8+. No third-party packages needed.

## Running it

```bash
cd expense_tracker
python main.py
```

You'll see a menu:

```
==============================
      EXPENSE TRACKER
==============================
1. Add Expense
2. View All Expenses
3. View by Category
4. View by Date Range
5. Category Summary
6. Monthly Summary
7. Delete Expense
8. Export to CSV
9. Exit
==============================
```

Follow the prompts. Dates use `YYYY-MM-DD` format; leave the date field blank
when adding an expense to default to today.

## Running the tests

```bash
python -m unittest test_tracker.py -v
```

## Using it as a library

The `ExpenseTracker` class in `tracker.py` is independent of the CLI, so you
can drive it from your own scripts or a future GUI/web front end:

```python
from tracker import ExpenseTracker

tracker = ExpenseTracker()
tracker.add_expense(12.50, "Food", "Coffee and a sandwich")
print(tracker.summary_by_category())
```

## Extending it

Ideas for taking this further:
- Swap `storage.py` for a SQLite-backed implementation
- Add a budget-per-category feature with over-budget warnings
- Build a Flask/FastAPI web UI on top of `ExpenseTracker`
- Add recurring expenses
