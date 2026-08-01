# Smart Expense Tracker API

A REST API for managing personal expenses. It supports adding expenses, listing all expenses, filtering by category, calculating totals, and deleting expenses.

Bonus included: OpenAPI/Swagger documentation is available automatically through FastAPI.

## Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pytest
- Local JSON file storage

## Project Structure

```text
your-repo/
  README.md
  AI_NOTES.md
  requirements.txt
  src/
    __init__.py
    main.py
    models.py
    storage.py
  tests/
    test_api.py
```

## Install Dependencies

Recommended clean setup:

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

On macOS/Linux:

```bash
python -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

If you already manage your own virtual environment, this also works:

```bash
python -m pip install -r requirements.txt
```

## Start the Server

On Windows PowerShell:

```powershell
.\.venv\Scripts\python -m uvicorn src.main:app --reload
```

On macOS/Linux:

```bash
./.venv/bin/python -m uvicorn src.main:app --reload
```

Or, if `uvicorn` is already on your PATH:

```bash
uvicorn src.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

Swagger docs are available at:

```text
http://127.0.0.1:8000/docs
```

## Run Tests

On Windows PowerShell:

```powershell
.\.venv\Scripts\python -m pytest
```

On macOS/Linux:

```bash
./.venv/bin/python -m pytest
```

Or, if `pytest` is already on your PATH:

```bash
pytest
```

## API Endpoints

### Health Check

```http
GET /
```

### Add an Expense

```http
POST /expenses
```

Example request:

```json
{
  "title": "Lunch",
  "amount": 12.5,
  "category": "Food",
  "date": "2026-08-01"
}
```

The API generates a UUID `id` for each expense.

### View All Expenses

```http
GET /expenses
```

### Filter Expenses by Category

```http
GET /expenses?category=Food
```

Category matching is case-insensitive.

### Calculate Total Expenses

Overall total:

```http
GET /expenses/total
```

Total by category:

```http
GET /expenses/total?category=Food
```

### Delete an Expense

```http
DELETE /expenses/{expense_id}
```

Returns HTTP `204 No Content` when the expense is deleted.

## Data Storage

Expenses are stored in a local JSON file named `expenses.json` by default. The storage path can be changed with the `EXPENSES_DB_PATH` environment variable, which is also used by the test suite to isolate test data.

Example:

```bash
EXPENSES_DB_PATH=./my-expenses.json uvicorn src.main:app --reload
```

On Windows PowerShell:

```powershell
$env:EXPENSES_DB_PATH = ".\my-expenses.json"
uvicorn src.main:app --reload
```
