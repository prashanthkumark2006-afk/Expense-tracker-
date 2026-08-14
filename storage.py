"""JSON file-based storage for expenses."""
import json
import os
from typing import List

from models import Expense


class Storage:
    """Handles reading and writing expenses to a JSON file on disk."""

    def __init__(self, filepath: str = "data/expenses.json"):
        self.filepath = filepath
        directory = os.path.dirname(self.filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)
        if not os.path.exists(self.filepath):
            self._write([])

    def _read(self) -> List[dict]:
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: List[dict]) -> None:
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def load_all(self) -> List[Expense]:
        return [Expense.from_dict(d) for d in self._read()]

    def save_all(self, expenses: List[Expense]) -> None:
        self._write([e.to_dict() for e in expenses])
