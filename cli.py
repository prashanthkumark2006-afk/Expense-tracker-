"""Command-line interface for the expense tracker."""
import csv

from tracker import ExpenseTracker

MENU = """
==============================
      EXPENSE TRACKER
==============================
1. Add Expense
2. View All Expenses
3. View by Category
4. View by Date Range
5. Category Summary
6. Monthly Summary
7. Delete Expense
8. Export to CSV
9. Exit
==============================
"""


def print_table(expenses) -> None:
    if not expenses:
        print("No expenses found.\n")
        return
    print(f"{'ID':<5}{'Date':<12}{'Category':<15}{'Amount':<10}Description")
    print("-" * 60)
    for e in expenses:
        print(f"{e.id:<5}{e.date:<12}{e.category:<15}{e.amount:<10.2f}{e.description}")
    print("-" * 60)
    print(f"Total: {sum(e.amount for e in expenses):.2f}\n")


def add_expense(tracker: ExpenseTracker) -> None:
    try:
        amount = float(input("Amount: ").strip())
        category = input("Category (e.g. Food, Travel): ").strip()
        description = input("Description: ").strip()
        date_str = input("Date (YYYY-MM-DD, blank = today): ").strip()
        expense = tracker.add_expense(amount, category, description, date_str or None)
        print(f"Added expense #{expense.id}\n")
    except ValueError as e:
        print(f"Error: {e}\n")


def view_all(tracker: ExpenseTracker) -> None:
    print_table(tracker.get_all())


def view_by_category(tracker: ExpenseTracker) -> None:
    category = input("Category: ").strip()
    print_table(tracker.get_by_category(category))


def view_by_date_range(tracker: ExpenseTracker) -> None:
    start = input("Start date (YYYY-MM-DD): ").strip()
    end = input("End date (YYYY-MM-DD): ").strip()
    print_table(tracker.get_by_date_range(start, end))


def category_summary(tracker: ExpenseTracker) -> None:
    summary = tracker.summary_by_category()
    if not summary:
        print("No expenses recorded yet.\n")
        return
    print(f"\n{'Category':<15}Amount")
    print("-" * 30)
    for cat, amt in summary.items():
        print(f"{cat:<15}{amt:.2f}")
    print(f"\nGrand Total: {tracker.total_spent():.2f}\n")


def monthly_summary(tracker: ExpenseTracker) -> None:
    try:
        year = int(input("Year (e.g. 2026): ").strip())
        month = int(input("Month (1-12): ").strip())
    except ValueError:
        print("Invalid year or month.\n")
        return
    result = tracker.monthly_summary(year, month)
    print(f"\nSummary for {year}-{month:02d}")
    print(f"Total spent: {result['total']:.2f} across {result['count']} expenses")
    for cat, amt in result["by_category"].items():
        print(f"  {cat:<15}{amt:.2f}")
    print()


def delete_expense(tracker: ExpenseTracker) -> None:
    try:
        expense_id = int(input("Expense ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.\n")
        return
    if tracker.delete_expense(expense_id):
        print(f"Deleted expense #{expense_id}\n")
    else:
        print(f"No expense found with ID {expense_id}\n")


def export_csv(tracker: ExpenseTracker) -> None:
    filename = input("Export filename (default: expenses_export.csv): ").strip()
    filename = filename or "expenses_export.csv"
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Date", "Category", "Amount", "Description"])
        for e in tracker.get_all():
            writer.writerow([e.id, e.date, e.category, e.amount, e.description])
    print(f"Exported to {filename}\n")


def run() -> None:
    tracker = ExpenseTracker()
    actions = {
        "1": add_expense,
        "2": view_all,
        "3": view_by_category,
        "4": view_by_date_range,
        "5": category_summary,
        "6": monthly_summary,
        "7": delete_expense,
        "8": export_csv,
    }
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        if choice == "9":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(tracker)
        else:
            print("Invalid option. Try again.\n")


if __name__ == "__main__":
    run()
