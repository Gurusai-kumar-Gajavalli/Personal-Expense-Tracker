"""
Unit tests for Personal Expense Tracker (Module 02).
Run with: python -m unittest test_expense_tracker.py
"""

import tempfile
import unittest
from pathlib import Path

from expense_tracker import (
    add_expense,
    compute_summary,
    delete_expense,
    export_to_csv,
    filter_by_category,
    load_expenses,
    save_expenses,
)


class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.expenses = []
        add_expense(self.expenses, 150.0, "Food", "Lunch", "2026-10-29")
        add_expense(self.expenses, 80.5, "Transport", "Metro pass", "2026-10-30")
        add_expense(self.expenses, 250.0, "Food", "Groceries", "2026-10-31")

    def test_add_expense_and_ids(self):
        self.assertEqual(len(self.expenses), 3)
        self.assertEqual([e["id"] for e in self.expenses], [1, 2, 3])
        with self.assertRaises(ValueError):
            add_expense(self.expenses, -10, "Food", "Invalid")

    def test_filter_by_category(self):
        food = filter_by_category(self.expenses, "food")
        self.assertEqual(len(food), 2)
        self.assertEqual(sum(e["amount"] for e in food), 400.0)

    def test_compute_summary(self):
        summary = compute_summary(self.expenses)
        self.assertEqual(summary["count"], 3)
        self.assertEqual(summary["total"], 480.5)
        self.assertEqual(summary["highest"]["description"], "Groceries")
        self.assertEqual(summary["by_category"]["Food"], 400.0)

    def test_delete_expense(self):
        self.assertTrue(delete_expense(self.expenses, 2))
        self.assertFalse(delete_expense(self.expenses, 99))
        self.assertEqual(len(self.expenses), 2)

    def test_save_load_and_csv_export(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            json_path = Path(tmpdir) / "expenses.json"
            csv_path = Path(tmpdir) / "export.csv"

            save_expenses(self.expenses, json_path)
            loaded = load_expenses(json_path)
            self.assertEqual(loaded, self.expenses)

            export_to_csv(loaded, csv_path)
            self.assertTrue(csv_path.exists())
            lines = csv_path.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 4)  # header + 3 rows


if __name__ == "__main__":
    unittest.main()
