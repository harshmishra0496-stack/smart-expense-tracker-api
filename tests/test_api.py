import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("EXPENSES_DB_PATH", str(tmp_path / "expenses.json"))

    from src import main

    importlib.reload(main)
    return TestClient(main.app)


def create_expense(client, title="Lunch", amount=12.5, category="Food"):
    response = client.post(
        "/expenses",
        json={
            "title": title,
            "amount": amount,
            "category": category,
            "date": "2026-08-01",
        },
    )
    assert response.status_code == 201
    return response.json()


def test_health_check(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "smart-expense-tracker-api",
    }


def test_add_and_view_all_expenses(client):
    created = create_expense(client)

    response = client.get("/expenses")

    assert response.status_code == 200
    expenses = response.json()
    assert len(expenses) == 1
    assert expenses[0]["id"] == created["id"]
    assert expenses[0]["title"] == "Lunch"
    assert expenses[0]["amount"] == 12.5
    assert expenses[0]["category"] == "Food"
    assert expenses[0]["date"] == "2026-08-01"


def test_filter_expenses_by_category_case_insensitive(client):
    create_expense(client, title="Lunch", amount=12.5, category="Food")
    create_expense(client, title="Train", amount=4.25, category="Transport")
    create_expense(client, title="Coffee", amount=3.75, category="food")

    response = client.get("/expenses", params={"category": "FOOD"})

    assert response.status_code == 200
    assert [expense["title"] for expense in response.json()] == ["Lunch", "Coffee"]


def test_total_expenses_overall_and_by_category(client):
    create_expense(client, title="Lunch", amount=12.5, category="Food")
    create_expense(client, title="Train", amount=4.25, category="Transport")
    create_expense(client, title="Coffee", amount=3.75, category="Food")

    overall = client.get("/expenses/total")
    food = client.get("/expenses/total", params={"category": "Food"})

    assert overall.status_code == 200
    assert overall.json() == {"total": 20.5, "category": None}
    assert food.status_code == 200
    assert food.json() == {"total": 16.25, "category": "Food"}


def test_delete_expense(client):
    created = create_expense(client)

    delete_response = client.delete(f"/expenses/{created['id']}")
    list_response = client.get("/expenses")

    assert delete_response.status_code == 204
    assert list_response.json() == []


def test_delete_unknown_expense_returns_404(client):
    response = client.delete("/expenses/missing-id")

    assert response.status_code == 404
    assert response.json() == {"detail": "Expense not found"}


def test_rejects_invalid_expense_amount(client):
    response = client.post(
        "/expenses",
        json={
            "title": "Broken",
            "amount": -1,
            "category": "Misc",
            "date": "2026-08-01",
        },
    )

    assert response.status_code == 422

