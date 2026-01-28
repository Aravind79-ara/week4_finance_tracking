from .filehandling import load_expenses, save_expenses
from .expense import Expense
from datetime import datetime

class ExpenseManager:
    def __init__(self):
        self.expenses = load_expenses()

    def add_expense(self):
        amount = float(input("Amount: "))
        category = input("Category: ")
        description = input("Description: ")
        date = datetime.now().strftime("%Y-%m-%d")

        expense = Expense(amount, category, description, date)
        self.expenses.append(expense.to_dict())
        save_expenses(self.expenses)
        print("Expense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found.")
            return
        for e in self.expenses:
            print(e)
