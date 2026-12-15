import tkinter as tk
from tkinter import messagebox

from expense_tracker import add_expense, load_expenses, save_expenses, total_amount

expenses = load_expenses()
shown = []


def show_expenses():
    global shown
    word = search_box.get().lower()
    shown = []
    list_box.delete(0, tk.END)

    for expense in expenses:
        text = expense["category"] + " " + expense["note"]
        if word in text.lower():
            shown.append(expense)
            line = f'{expense["date"]}   {expense["category"]}   {expense["note"]}   ₹{expense["amount"]}'
            list_box.insert(tk.END, line)

    total_label.config(text=f"Total: ₹{total_amount(expenses)}")


def add_clicked():
    try:
        amount = float(amount_box.get())
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Oops", "Please type a correct amount, like 250")
        return

    add_expense(expenses, amount, category_box.get(), note_box.get())
    amount_box.delete(0, tk.END)
    note_box.delete(0, tk.END)
    show_expenses()


def delete_clicked():
    selected = list_box.curselection()
    if not selected:
        messagebox.showinfo("Select one", "Click an expense first, then delete.")
        return
    expenses.remove(shown[selected[0]])
    save_expenses(expenses)
    show_expenses()


window = tk.Tk()
window.title("My Expense Tracker")
window.geometry("520x480")

tk.Label(window, text="My Expense Tracker", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(window, text="Amount (₹)").pack()
amount_box = tk.Entry(window, width=30)
amount_box.pack()

tk.Label(window, text="Category").pack()
category_box = tk.Entry(window, width=30)
category_box.insert(0, "Food")
category_box.pack()

tk.Label(window, text="Note").pack()
note_box = tk.Entry(window, width=30)
note_box.pack()

tk.Button(window, text="Add Expense", command=add_clicked).pack(pady=8)
tk.Button(window, text="Delete Selected", command=delete_clicked).pack()

tk.Label(window, text="Search").pack(pady=(10, 0))
search_box = tk.Entry(window, width=30)
search_box.pack()
search_box.bind("<KeyRelease>", lambda event: show_expenses())

list_box = tk.Listbox(window, width=65, height=10)
list_box.pack(pady=10)

total_label = tk.Label(window, text="Total: ₹0", font=("Arial", 14, "bold"))
total_label.pack()

show_expenses()
window.mainloop()
