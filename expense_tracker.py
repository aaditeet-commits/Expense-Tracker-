import sqlite3
from tkinter import *
from tkinter import messagebox, ttk

# ---------------- Database ---------------- #
# Connect to SQLite database (it will create one if not exist)
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL,
    date TEXT
)
""")
conn.commit()

# ---------------- Functions ---------------- #
def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()
    date = date_entry.get()

    if category == "" or amount == "" or date == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return

    try:
        cursor.execute("INSERT INTO expenses (category, amount, date) VALUES (?, ?, ?)",
                       (category, float(amount), date))
        conn.commit()
        messagebox.showinfo("Success", "Expense added successfully!")
        show_expenses()
        category_entry.delete(0, END)
        amount_entry.delete(0, END)
        date_entry.delete(0, END)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_expenses():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM expenses")
    for row in cursor.fetchall():
        tree.insert("", END, values=row)

def delete_expense():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Select item", "Please select an expense to delete")
        return
    item = tree.item(selected_item)
    expense_id = item["values"][0]
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    show_expenses()
    messagebox.showinfo("Deleted", "Expense deleted successfully!")

# ---------------- GUI ---------------- #
root = Tk()
root.title("Expense Tracker")
root.geometry("500x500")
root.resizable(False, False)

# Title
Label(root, text="Expense Tracker", font=("Arial", 18, "bold"), fg="blue").pack(pady=10)

# Input fields
frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="Category:").grid(row=0, column=0, padx=5, pady=5)
category_entry = Entry(frame)
category_entry.grid(row=0, column=1, padx=5, pady=5)

Label(frame, text="Amount:").grid(row=1, column=0, padx=5, pady=5)
amount_entry = Entry(frame)
amount_entry.grid(row=1, column=1, padx=5, pady=5)

Label(frame, text="Date (YYYY-MM-DD):").grid(row=2, column=0, padx=5, pady=5)
date_entry = Entry(frame)
date_entry.grid(row=2, column=1, padx=5, pady=5)

# Buttons
Button(root, text="Add Expense", command=add_expense, bg="lightgreen", width=20).pack(pady=5)
Button(root, text="Delete Selected", command=delete_expense, bg="lightcoral", width=20).pack(pady=5)

# Expense list
tree = ttk.Treeview(root, columns=("ID", "Category", "Amount", "Date"), show="headings")
tree.heading("ID", text="ID")
tree.heading("Category", text="Category")
tree.heading("Amount", text="Amount")
tree.heading("Date", text="Date")
tree.pack(fill=BOTH, expand=True, pady=10)

show_expenses()

root.mainloop()

# Close DB when window closes
conn.close()
