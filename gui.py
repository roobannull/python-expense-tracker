"""Graphical window for the Python Expense Tracker.

Run it with:
    python gui.py
"""

import tkinter as tk
from tkinter import messagebox, ttk

from expense_tracker import ExpenseTracker


class ExpenseTrackerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Python Expense Tracker")
        self.root.geometry("640x520")
        self.tracker = ExpenseTracker("expenses.json")

        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar(value="Food")
        self.description_var = tk.StringVar()
        self.total_var = tk.StringVar(value="Total: ₹0.00")

        self._build_layout()
        self.refresh()

    def _build_layout(self) -> None:
        frame = ttk.Frame(self.root, padding=16)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Python Expense Tracker", font=("Arial", 18, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Add an expense and see your total calculate automatically.").pack(anchor="w", pady=(0, 14))

        form = ttk.Frame(frame)
        form.pack(fill="x")

        ttk.Label(form, text="Amount (₹)").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=4)
        ttk.Entry(form, textvariable=self.amount_var, width=18).grid(row=0, column=1, pady=4)

        ttk.Label(form, text="Category").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=4)
        ttk.Combobox(
            form,
            textvariable=self.category_var,
            values=["Food", "Travel", "Shopping", "Bills", "Education", "Other"],
            width=16,
        ).grid(row=1, column=1, pady=4)

        ttk.Label(form, text="Description").grid(row=2, column=0, sticky="w", padx=(0, 8), pady=4)
        ttk.Entry(form, textvariable=self.description_var, width=34).grid(row=2, column=1, pady=4)

        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=12)
        ttk.Button(buttons, text="Add Expense", command=self.add_expense).pack(side="left")
        ttk.Button(buttons, text="Delete Selected", command=self.delete_selected).pack(side="left", padx=8)
        ttk.Label(buttons, textvariable=self.total_var, font=("Arial", 13, "bold")).pack(side="right")

        columns = ("id", "date", "category", "description", "amount")
        self.table = ttk.Treeview(frame, columns=columns, show="headings", height=12)
        for column, title, width in [
            ("id", "ID", 45),
            ("date", "Date", 95),
            ("category", "Category", 110),
            ("description", "Description", 220),
            ("amount", "Amount (₹)", 110),
        ]:
            self.table.heading(column, text=title)
            self.table.column(column, width=width)
        self.table.pack(fill="both", expand=True)

    def add_expense(self) -> None:
        try:
            amount = float(self.amount_var.get())
            self.tracker.add_expense(
                amount,
                self.category_var.get(),
                self.description_var.get(),
            )
        except ValueError as error:
            messagebox.showerror("Invalid expense", str(error) or "Enter a valid amount.")
            return

        self.amount_var.set("")
        self.description_var.set("")
        self.refresh()

    def delete_selected(self) -> None:
        selected = self.table.selection()
        if not selected:
            messagebox.showinfo("Select an expense", "Click an expense first, then delete it.")
            return
        expense_id = int(self.table.item(selected[0], "values")[0])
        self.tracker.delete_expense(expense_id)
        self.refresh()

    def refresh(self) -> None:
        for row in self.table.get_children():
            self.table.delete(row)
        for expense in self.tracker.list_expenses():
            self.table.insert(
                "",
                "end",
                values=(
                    expense.id,
                    expense.date,
                    expense.category,
                    expense.description,
                    f"{expense.amount:.2f}",
                ),
            )
        self.total_var.set(f"Total: ₹{self.tracker.total():.2f}")


def main() -> None:
    root = tk.Tk()
    ExpenseTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
