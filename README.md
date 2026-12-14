# Library Management System

A small Flask + SQLite web app for the CS-4404 DevOps course project.

## Features (Milestone 1)
- Add a book (title and author are required)
- List all books with their status ("Available")
- Delete a book

## Tech stack
Python, Flask, SQLite (`sqlite3`), Jinja templates, plain CSS, pytest.

## Run locally (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000 in your browser.

## Run tests
```powershell
pytest
```

## Configuration
| Variable | Default | Meaning |
|----------|---------|---------|
| `DB_PATH` | `library.db` | Path of the SQLite database file |

The database and the `books` table are created automatically on first run.
