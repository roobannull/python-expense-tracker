import os

import expense_tracker

expense_tracker.FILE = "test_expenses.json"

expenses = []
expense_tracker.add_expense(expenses, 250, "Food", "Lunch")
expense_tracker.add_expense(expenses, 120, "Travel", "Bus")

assert len(expenses) == 2
assert expense_tracker.total_amount(expenses) == 370
assert len(expense_tracker.load_expenses()) == 2

os.remove("test_expenses.json")
print("All tests passed")
