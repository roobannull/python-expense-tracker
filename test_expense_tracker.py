import os

import expense_tracker

expense_tracker.FILE = "test_expenses.json"

expenses = []
expense_tracker.add_expense(expenses, 250, "Food", "Lunch")
expense_tracker.add_expense(expenses, 120, "Travel", "Bus")
expense_tracker.add_expense(expenses, 50, "  ", "  Notebook  ")

assert len(expenses) == 3
assert expense_tracker.total_amount(expenses) == 420
assert len(expense_tracker.load_expenses()) == 3
assert expenses[2]["category"] == "Other"
assert expenses[2]["note"] == "Notebook"

expense_tracker.add_expense(expenses, 10.577, "Food", "Tea")
assert expenses[3]["amount"] == 10.58

os.remove("test_expenses.json")
print("All tests passed")
