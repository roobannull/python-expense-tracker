import json
import os
from datetime import date

FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses, amount, category, note):
    category = category.strip()
    if category == "":
        category = "Other"
    expense = {
        "amount": round(amount, 2),
        "category": category,
        "note": note.strip(),
        "date": str(date.today()),
    }
    expenses.append(expense)
    save_expenses(expenses)


def total_amount(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return round(total, 2)
