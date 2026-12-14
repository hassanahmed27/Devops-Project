# Library Management System — CS-4404 DevOps Course Project

Student project. The student must explain every part in a viva, so keep things understandable.

## Project rules
- Stack: Python, Flask, SQLite (built-in `sqlite3`, no ORM), Jinja templates, plain CSS, pytest.
- Keep code small, simple and beginner friendly. No extra libraries, no login, no JavaScript frameworks.
- Explain everything to the user in Roman Urdu.
- Work only on the current milestone, then stop and wait for the user.
- Do not run `git commit` or `git push` yourself. Give the user the commands and explain each in one line.

## Technical conventions
- Database path comes from env var `DB_PATH` (with a local default), so Docker volumes and tests can use it.
- Database is created automatically on first run.
- App listens on host `0.0.0.0`, port `5000`.
- State-changing actions (e.g. delete) use POST. All SQL is parameterized (`?` placeholders).
- Tests use a temporary database.

## Course context (from CS-4404 guidelines)
Later work will cover: Git branches + merges, Dockerfile, docker-compose.yml,
GitHub Actions CI (install, test, Docker build on push), and a cloud deployment plan.
Issue/return and search features will be added later on separate Git branches.
