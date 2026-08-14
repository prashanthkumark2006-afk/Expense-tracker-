"""Unit tests for ExpenseTracker. Run with: python -m unittest test_tracker.py"""
import os
import tempfile
import unittest

from storage import Storage
from tracker import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        filepath = os.path.join(self.tmpdir.name, "expenses.json")
        self.tracker = ExpenseTracker(storage=Storage(filepath))

    def tearDown(self):
        self.tmpdir.cleanup()

    def test_add_expense(self):
        e = self.tracker.add_expense(50, "food", "Lunch", "2026-08-01")
        self.assertEqual(e.id, 1)
        self.assertEqual(e.category, "Food")
        self.assertEqual(len(self.tracker.get_all()), 1)

    def test_add_expense_rejects_non_positive_amount(self):
        with self.assertRaises(ValueError):
            self.tracker.add_expense(0, "Food", "Lunch")

    def test_add_expense_rejects_bad_date(self):
        with self.assertRaises(ValueError):
            self.tracker.add_expense(10, "Food", "Lunch", "01-08-2026")

    def test_delete_expense(self):
        e = self.tracker.add_expense(20, "Travel", "Bus fare", "2026-08-02")
        self.assertTrue(self.tracker.delete_expense(e.id))
        self.assertFalse(self.tracker.delete_expense(e.id))
        self.assertEqual(len(self.tracker.get_all()), 0)

    def test_get_by_category(self):
        self.tracker.add_expense(20, "Travel", "Bus", "2026-08-02")
        self.tracker.add_expense(15, "food", "Snack", "2026-08-03")
        results = self.tracker.get_by_category("Food")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].description, "Snack")

    def test_monthly_summary(self):
        self.tracker.add_expense(20, "Travel", "Bus", "2026-08-02")
        self.tracker.add_expense(15, "Food", "Snack", "2026-08-03")
        self.tracker.add_expense(100, "Rent", "August rent", "2026-07-31")
        summary = self.tracker.monthly_summary(2026, 8)
        self.assertEqual(summary["total"], 35)
        self.assertEqual(summary["count"], 2)

    def test_persistence_across_instances(self):
        self.tracker.add_expense(30, "Food", "Dinner", "2026-08-05")
        reloaded = ExpenseTracker(storage=self.tracker.storage)
        self.assertEqual(len(reloaded.get_all()), 1)


if __name__ == "__main__":
    unittest.main()
