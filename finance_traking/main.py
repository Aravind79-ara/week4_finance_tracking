from .expense_manager import ExpenseManager

class FinanceTracker:
    def __init__(self):
        self.manager = ExpenseManager()

    def run(self):
        print("=" * 60)
        print("  ARAVIND PERSONAL FINANCE TRACKER")
        print("=" * 60)

        while True:
            print("\n1. Add Expense")
            print("2. View Expenses")
            print("3. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.manager.add_expense()
            elif choice == "2":
                self.manager.view_expenses()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid choice")
