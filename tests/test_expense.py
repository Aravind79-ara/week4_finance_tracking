from finance_traking.expense import Expense

def test_expense_dict():
    e = Expense(100, "Food", "Lunch", "2026-01-01")
    assert e.to_dict()["amount"] == 100
