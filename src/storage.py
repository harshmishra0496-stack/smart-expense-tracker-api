import json
import os
from collections.abc import Sequence
from pathlib import Path
from tempfile import NamedTemporaryFile

from src.models import Expense


DEFAULT_DB_PATH = Path("expenses.json")


def get_db_path() -> Path:
    return Path(os.getenv("EXPENSES_DB_PATH", DEFAULT_DB_PATH))


class ExpenseStore:
    def __init__(self, path: Path | None = None):
        self.path = path or get_db_path()

    def list(self) -> list[Expense]:
        if not self.path.exists():
            return []

        with self.path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return [Expense.model_validate(item) for item in data]

    def save_all(self, expenses: Sequence[Expense]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = [expense.model_dump(mode="json") for expense in expenses]

        with NamedTemporaryFile(
            "w",
            encoding="utf-8",
            dir=self.path.parent,
            delete=False,
            suffix=".tmp",
        ) as temp_file:
            json.dump(payload, temp_file, indent=2)
            temp_path = Path(temp_file.name)

        temp_path.replace(self.path)

    def add(self, expense: Expense) -> Expense:
        expenses = self.list()
        expenses.append(expense)
        self.save_all(expenses)
        return expense

    def delete(self, expense_id: str) -> bool:
        expenses = self.list()
        remaining = [expense for expense in expenses if expense.id != expense_id]

        if len(remaining) == len(expenses):
            return False

        self.save_all(remaining)
        return True
