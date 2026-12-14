# Module 02: Python Mini Project — Personal Expense Tracker

A beginner-friendly, pure-Python command-line **Personal Expense Tracker** built for **Module 02: Python Mini Project** (`29/10/2026 – 01/11/2026`).

## Objectives Covered
1. Apply Python fundamentals (variables, lists, dictionaries, loops, conditionals, functions, file I/O, and error handling) to build a practical mini project.
2. Structure, test, and upload the completed project to GitHub.

## Features
- **Add Expenses:** Record amount, category, description, and date (defaults to today).
- **View All Expenses:** Display all saved expenses in a clean aligned table.
- **Filter by Category:** Quickly list spending under a specific category.
- **Spending Summary:** View total spent, average expense, highest expense, and category-wise percentage breakdown.
- **Delete Expense:** Remove entries by ID.
- **Export to CSV:** Export all recorded expenses to a `.csv` spreadsheet.
- **Persistent Storage:** Automatically saves and loads records in `expenses.json` using Python's built-in `json` module (zero external dependencies).

## Project Structure
```text
module-02-expense-tracker/
├── README.md
├── .gitignore
├── expense_tracker.py
└── test_expense_tracker.py
```

## How to Run
Requires Python 3.8+ (no `pip install` needed):

```bash
python expense_tracker.py
```

## Run Unit Tests
```bash
python -m unittest test_expense_tracker.py -v
```

## Sample Output
```text
ID   Date         Category            Amount  Description
-----------------------------------------------------------------
1    2026-10-29   Food                150.00  Lunch
2    2026-10-30   Transport            80.50  Metro pass
3    2026-10-31   Food                250.00  Groceries

=== Spending Summary ===
Total Entries   : 3
Total Spent     : 480.50
Average Expense : 160.17
Highest Expense : 250.00 (Food - Groceries)

Breakdown by Category:
  - Food           :     400.00 ( 83.2%)
  - Transport      :      80.50 ( 16.8%)
```
