# AI Notes

## 1. Which parts were AI-generated vs. written by me

This project was generated with assistance from ChatGPT/Codex. The initial project structure, FastAPI endpoint implementation, JSON storage layer, validation models, tests, README, and this AI_NOTES.md file were drafted by AI.

The human direction was the assignment brief and the requirement to make the project complete, easy to run, and suitable for automated evaluation.

## 2. What I validated, tested, or changed in the AI output, and why

I validated the generated project against the assignment requirements:

- Confirmed the required files and folders exist: `README.md`, `AI_NOTES.md`, `src/`, and `tests/`.
- Confirmed the API supports adding, viewing, filtering, totaling, and deleting expenses.
- Confirmed the README contains exact install, run, and test commands.
- Confirmed tests cover successful behavior and important error cases.
- Confirmed the app uses a local JSON file rather than an external database.
- Confirmed FastAPI exposes Swagger/OpenAPI docs at `/docs`, which is the selected optional bonus.

I also verified the code by running the automated test suite with `pytest`.

## 3. AI suggestions I decided not to use, and why

I did not use a database such as SQLite or PostgreSQL because the assignment explicitly says no database is required, and JSON storage keeps the project easier to review and run.

I did not add multiple bonus features because the instructions say to pick at most one. I chose OpenAPI/Swagger docs because FastAPI provides it cleanly without making the API more complicated.

I did not add authentication, user accounts, or deployment-specific configuration because they are outside the requested scope and would make automated evaluation less predictable.

