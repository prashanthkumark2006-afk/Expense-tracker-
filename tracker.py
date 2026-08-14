"""Core business logic for the expense tracker."""
from collections import defaultdict
from datetime import datetime
from typing import Dict, List, Optional

from models import Expense
from storage import Storage


class ExpenseTracker:
    """In-memory expense list backed by a Storage instance for persistence."""

    def __init__(self, storage: Optional[Storage] = None):
        self.storage = storage or Storage()
        self.expenses: List[Expense] = self.storage.load_all()

    def _next_id(self) -> int:
        return max((e.id for e in self.expenses), default=0) + 1

    def add_expense(
        self,
        amount: float,
        category: str,
        description: str,
        date_str: Optional[str] = None,
    ) -> Expense:
        if amount <= 0:
            raise ValueError("Amount must be a positive number.")
        if not category.strip():
            raise ValueError("Category cannot be empty.")

        date_str = date_str or datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        expense = Expense(
            id=self._next_id(),
            amount=round(amount, 2),
            category=category.strip().title(),
            description=description.strip(),
            date=date_str,
        )
        self.expenses.append(expense)
        self._save()
        return expense

    def delete_expense(self, expense_id: int) -> bool:
        original_len = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        if len(self.expenses) < original_len:
            self._save()
            return True
        return False

    def get_all(self) -> List[Expense]:
        return sorted(self.expenses, key=lambda e: e.date)

    def get_by_category(self, category: str) -> List[Expense]:
        category = category.strip().title()
        return [e for e in self.get_all() if e.category == category]

    def get_by_date_range(self, start: str, end: str) -> List[Expense]:
        return [e for e in self.get_all() if start <= e.date <= end]

    def total_spent(self, expenses: Optional[List[Expense]] = None) -> float:
        subset = expenses if expenses is not None else self.expenses
        return round(sum(e.amount for e in subset), 2)

    def summary_by_category(self) -> Dict[str, float]:
        totals: Dict[str, float] = defaultdict(float)
        for e in self.expenses:
            totals[e.category] += e.amount
        return {k: round(v, 2) for k, v in sorted(totals.items(), key=lambda x: -x[1])}

    def monthly_summary(self, year: int, month: int) -> dict:
        prefix = f"{year:04d}-{month:02d}"
        month_expenses = [e for e in self.expenses if e.date.startswith(prefix)]
        totals: Dict[str, float] = defaultdict(float)
        for e in month_expenses:
            totals[e.category] += e.amount
        return {
            "total": self.total_spent(month_expenses),
            "count": len(month_expenses),
            "by_category": {k: round(v, 2) for k, v in sorted(totals.items(), key=lambda x: -x[1])},
        }

    def categories(self) -> List[str]:
        return sorted(set(e.category for e in self.expenses))

    def _save(self) -> None:
        self.storage.save_all(self.expenses)
