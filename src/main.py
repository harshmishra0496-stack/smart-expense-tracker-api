from decimal import Decimal
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query, Response, status

from src.models import Expense, ExpenseCreate, TotalResponse
from src.storage import ExpenseStore


app = FastAPI(
    title="Smart Expense Tracker API",
    description="Manage personal expenses with JSON-file persistence.",
    version="1.0.0",
)


def get_store() -> ExpenseStore:
    return ExpenseStore()


def normalize_category(category: str) -> str:
    return category.strip().casefold()


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "smart-expense-tracker-api"}


@app.post("/expenses", response_model=Expense, status_code=status.HTTP_201_CREATED)
def add_expense(expense: ExpenseCreate) -> Expense:
    new_expense = Expense(id=str(uuid4()), **expense.model_dump())
    return get_store().add(new_expense)


@app.get("/expenses", response_model=list[Expense])
def list_expenses(
    category: str | None = Query(default=None, min_length=1, max_length=100),
) -> list[Expense]:
    expenses = get_store().list()

    if category is None:
        return expenses

    requested_category = normalize_category(category)
    return [
        expense
        for expense in expenses
        if normalize_category(expense.category) == requested_category
    ]


@app.get("/expenses/total", response_model=TotalResponse)
def total_expenses(
    category: str | None = Query(default=None, min_length=1, max_length=100),
) -> TotalResponse:
    expenses = list_expenses(category)
    total = sum((expense.amount for expense in expenses), Decimal("0"))
    return TotalResponse(total=total, category=category)


@app.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: str) -> Response:
    deleted = get_store().delete(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)

