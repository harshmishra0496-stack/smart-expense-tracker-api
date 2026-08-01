from datetime import date
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, Field, field_serializer


Money = Annotated[Decimal, Field(gt=0, max_digits=12, decimal_places=2)]
NonEmptyText = Annotated[str, Field(min_length=1, max_length=100)]


class ExpenseCreate(BaseModel):
    title: NonEmptyText
    amount: Money
    category: NonEmptyText
    date: date

    @field_serializer("amount")
    def serialize_amount(self, amount: Decimal) -> float:
        return float(amount)


class Expense(ExpenseCreate):
    id: str


class TotalResponse(BaseModel):
    total: Decimal
    category: str | None = None

    @field_serializer("total")
    def serialize_total(self, total: Decimal) -> float:
        return float(total)
