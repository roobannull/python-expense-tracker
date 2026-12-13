# Python Expense Tracker

This is a small project I built while learning Python. I wanted something useful, so I made an expense tracker — I can add my daily expenses and it shows me the total.

It has two ways to use it:
- `gui.py` — opens a small window, like a calculator app
- `expense_tracker.py` — run it from the terminal

## How to run

For the window version:

```bash
python gui.py
```

For the terminal version:

```bash
python expense_tracker.py add 250 Food "Lunch with friends"
python expense_tracker.py add 120 Travel "Bus fare"
python expense_tracker.py list
python expense_tracker.py summary
```

## What it can do

- Add an expense with amount, category and description
- Show all expenses in a list
- Calculate the total automatically
- Monthly summary, category wise
- Delete an expense
- Export to CSV file
- Expenses are saved in a JSON file, so they don't disappear when I close it

## Run tests

```bash
python -m unittest
```

## What I learned

- How classes work in Python (I made an `Expense` class and an `ExpenseTracker` class)
- Saving data in a JSON file and loading it again
- Taking input from the terminal with `argparse`
- Making a small GUI window with `tkinter`
- Writing simple unit tests

## Next I want to add

- [ ] Monthly budget limit with a warning
- [ ] Search expenses by name
- [ ] A simple chart for monthly spending
