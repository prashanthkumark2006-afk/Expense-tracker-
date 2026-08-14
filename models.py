"""Data model for a single expense entry."""
from dataclasses import dataclass, asdict


@dataclass
class Expense:
    id: int
    amount: float
    category: str
    description: str
    date: str  # ISO format: YYYY-MM-DD

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Expense":
        return Expense(
            id=data["id"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data["date"],
        )
