# My Expense Tracker

This is a small Python project I made while learning. I add my daily
expenses in a window and it shows my total automatically.

Earlier I made it with terminal commands. That was slow and confusing,
so I removed all commands. Now it is only a simple window app.

## How to run

1. Open this folder in VS Code.
2. Open `gui.py`.
3. Press the **Run button** (▶) at the top right.

That is all. No terminal commands to type.

## What it can do

- Add an expense: amount, category and note
- See all expenses in a list
- Total calculates automatically
- Search expenses by name
- Delete a selected expense
- Expenses are saved, so they stay after closing the app

## Files

- `gui.py` — the app window I see and click
- `expense_tracker.py` — saves and loads my expenses
- `test_expense_tracker.py` — small tests I run with the Run button

## What I learned

- Making a window with tkinter
- Buttons, entry boxes and a list box
- Saving data in a JSON file
- Keeping code small and simple is better than adding many features

## Next I want to add

- [ ] Monthly budget limit with a warning
- [ ] A simple chart for monthly spending
