"""
Module 02: Python Mini Project — Personal Expense Tracker (CLI)
Features:
  - Add new expenses with date, category, amount, and description
  - View all expenses in a formatted table
  - Filter expenses by category
  - View spending summary (total, average, highest, and category breakdown)
  - Delete an expense by ID
  - Export expenses to CSV
  - Persistent local storage using JSON (standard library only)
"""

import csv
import json
from datetime import datetime
from pathlib import Path

DEFAULT_DATA_FILE = Path("expenses.json")
CATEGORIES = ["Food", "Transport", "Utilities", "Entertainment", "Education", "Shopping", "Other"]


def load_expenses(filepath=DEFAULT_DATA_FILE):
    """Load expenses list from a JSON file."""
    path = Path(filepath)
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_expenses(expenses, filepath=DEFAULT_DATA_FILE):
    """Save expenses list to a JSON file."""
    path = Path(filepath)
    with path.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses, amount, category, description, date_str=None):
    """Add a new expense dictionary to the list and return it."""
    if amount <= 0:
        raise ValueError("Amount must be greater than 0.")
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")
    else:
        # Validate date format YYYY-MM-DD
        datetime.strptime(date_str, "%Y-%m-%d")

    next_id = max((e["id"] for e in expenses), default=0) + 1
    entry = {
        "id": next_id,
        "date": date_str,
        "category": category.strip() or "Other",
        "amount": round(float(amount), 2),
        "description": description.strip() or "-",
    }
    expenses.append(entry)
    return entry


def delete_expense(expenses, expense_id):
    """Delete an expense by ID. Returns True if deleted, False otherwise."""
    for idx, item in enumerate(expenses):
        if item["id"] == expense_id:
            expenses.pop(idx)
            return True
    return False


def filter_by_category(expenses, category):
    """Return all expenses matching a category (case-insensitive)."""
    target = category.strip().lower()
    return [e for e in expenses if e["category"].lower() == target]


def compute_summary(expenses):
    """Compute overall spending statistics and category-wise totals."""
    if not expenses:
        return {
            "count": 0,
            "total": 0.0,
            "average": 0.0,
            "highest": None,
            "by_category": {},
        }

    total = round(sum(e["amount"] for e in expenses), 2)
    average = round(total / len(expenses), 2)
    highest = max(expenses, key=lambda e: e["amount"])

    by_category = {}
    for e in expenses:
        cat = e["category"]
        by_category[cat] = round(by_category.get(cat, 0.0) + e["amount"], 2)

    return {
        "count": len(expenses),
        "total": total,
        "average": average,
        "highest": highest,
        "by_category": dict(sorted(by_category.items(), key=lambda x: x[1], reverse=True)),
    }


def export_to_csv(expenses, csv_filepath="expenses_export.csv"):
    """Export expenses to a CSV file."""
    path = Path(csv_filepath)
    fieldnames = ["id", "date", "category", "amount", "description"]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
    return path


def display_expenses(expenses):
    """Print expenses in a clean tabular format."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    header = f"{'ID':<4} {'Date':<12} {'Category':<15} {'Amount':>10}  {'Description'}"
    print("\n" + header)
    print("-" * len(header) + "-" * 15)
    for e in expenses:
        print(
            f"{e['id']:<4} {e['date']:<12} {e['category']:<15} "
            f"{e['amount']:>10.2f}  {e['description']}"
        )


def display_summary(expenses):
    """Print formatted spending summary."""
    summary = compute_summary(expenses)
    if summary["count"] == 0:
        print("\nNo expenses to summarize.")
        return

    print("\n=== Spending Summary ===")
    print(f"Total Entries   : {summary['count']}")
    print(f"Total Spent     : {summary['total']:.2f}")
    print(f"Average Expense : {summary['average']:.2f}")
    highest = summary["highest"]
    print(f"Highest Expense : {highest['amount']:.2f} ({highest['category']} - {highest['description']})")
    print("\nBreakdown by Category:")
    for cat, amt in summary["by_category"].items():
        pct = (amt / summary["total"]) * 100
        print(f"  - {cat:<15}: {amt:>10.2f} ({pct:5.1f}%)")


def prompt_add_expense(expenses, filepath):
    print("\nAvailable categories:", ", ".join(CATEGORIES))
    try:
        amount = float(input("Enter amount: ").strip())
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    category = input("Enter category (default: Other): ").strip() or "Other"
    description = input("Enter description: ").strip()
    date_input = input("Enter date YYYY-MM-DD (leave blank for today): ").strip() or None

    try:
        entry = add_expense(expenses, amount, category, description, date_input)
        save_expenses(expenses, filepath)
        print(f"Added expense #{entry['id']}: {entry['category']} - {entry['amount']:.2f}")
    except ValueError as err:
        print(f"Error: {err}")


def main(filepath=DEFAULT_DATA_FILE):
    expenses = load_expenses(filepath)
    print("========================================")
    print("   Personal Expense Tracker (Module 02) ")
    print("========================================")

    while True:
        print("\nMenu:")
        print("  1. Add Expense")
        print("  2. View All Expenses")
        print("  3. Filter by Category")
        print("  4. Spending Summary")
        print("  5. Delete Expense")
        print("  6. Export to CSV")
        print("  7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            prompt_add_expense(expenses, filepath)
        elif choice == "2":
            display_expenses(expenses)
        elif choice == "3":
            cat = input("Enter category to filter: ").strip()
            filtered = filter_by_category(expenses, cat)
            display_expenses(filtered)
        elif choice == "4":
            display_summary(expenses)
        elif choice == "5":
            try:
                exp_id = int(input("Enter Expense ID to delete: ").strip())
            except ValueError:
                print("Please enter a valid numeric ID.")
                continue
            if delete_expense(expenses, exp_id):
                save_expenses(expenses, filepath)
                print(f"Deleted expense #{exp_id}.")
            else:
                print(f"Expense #{exp_id} not found.")
        elif choice == "6":
            out_name = input("Enter CSV filename (default: expenses_export.csv): ").strip() or "expenses_export.csv"
            out_path = export_to_csv(expenses, out_name)
            print(f"Exported {len(expenses)} expenses to {out_path}")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1 to 7.")


if __name__ == "__main__":
    main()
