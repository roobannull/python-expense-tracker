import tempfile
import unittest
from pathlib import Path

from expense_tracker import ExpenseTracker


class ExpenseTrackerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = Path(self.temp_dir.name) / "expenses.json"
        self.tracker = ExpenseTracker(self.storage)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_add_and_list_expense(self) -> None:
        self.tracker.add_expense(250, "food", "Lunch", "2026-12-13")
        expenses = self.tracker.list_expenses()
        self.assertEqual(len(expenses), 1)
        self.assertEqual(expenses[0].category, "Food")
        self.assertEqual(expenses[0].amount, 250)

    def test_expenses_are_saved_to_disk(self) -> None:
        self.tracker.add_expense(100, "Travel", "Bus fare", "2026-12-13")
        reloaded = ExpenseTracker(self.storage)
        self.assertEqual(len(reloaded.list_expenses()), 1)

    def test_summary_by_category_and_month(self) -> None:
        self.tracker.add_expense(200, "Food", "Lunch", "2026-12-01")
        self.tracker.add_expense(300, "Food", "Dinner", "2026-12-02")
        self.tracker.add_expense(150, "Travel", "Metro", "2026-11-20")

        self.assertEqual(
            self.tracker.summary_by_category("2026-12"), {"Food": 500}
        )
        self.assertEqual(self.tracker.total("2026-12"), 500)
        self.assertEqual(self.tracker.total(), 650)

    def test_delete_expense(self) -> None:
        expense = self.tracker.add_expense(99, "Books", "Notebook", "2026-12-13")
        self.assertTrue(self.tracker.delete_expense(expense.id))
        self.assertFalse(self.tracker.delete_expense(999))
        self.assertEqual(self.tracker.list_expenses(), [])

    def test_invalid_amount_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.tracker.add_expense(0, "Food", "Free", "2026-12-13")


if __name__ == "__main__":
    unittest.main()
