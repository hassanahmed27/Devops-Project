# Library Management System

[![CI](https://github.com/hassanahmed27/Devops-Project/actions/workflows/ci.yml/badge.svg)](https://github.com/hassanahmed27/Devops-Project/actions/workflows/ci.yml)

A small Flask + SQLite web app for the CS-4404 DevOps course project.

## Features
- Add a book (title and author are required)
- List all books with summary cards (total, available, issued)
- Issue a book to a borrower, and return it
- Delete a book (only when it is available)
- Search by title or author (case insensitive)

## Tech stack
Python, Flask, SQLite (`sqlite3`), Jinja templates, plain CSS, pytest, Docker.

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

## Run with Docker
You need Docker Desktop running.

### Option 1: Docker Compose (recommended)
```powershell
docker compose up --build -d   # build the image and start the app
docker compose ps              # check that the "web" service is running
docker compose logs web        # see the app's output
docker compose down            # stop and remove the container (data is kept)
```
Open http://localhost:5000.

The database is stored in the named volume `library_library-data`
(mounted at `/app/data`, with `DB_PATH=/app/data/library.db`),
so books are kept after `docker compose down`.
`docker compose down -v` also deletes the volume, and all data with it.

### Option 2: plain Docker
```powershell
docker build -t library-app .
docker run -d -p 5000:5000 --name library library-app
docker logs library
docker stop library
docker rm library
```
Without a volume, the data is lost when the container is removed.

## CI (GitHub Actions)
The workflow in `.github/workflows/ci.yml` runs on every push to any branch
and on every pull request to `main`. On an `ubuntu-latest` runner it:

1. Checks out the code
2. Sets up Python 3.14.11 (same as the Dockerfile)
3. Installs the dependencies
4. Checks that all Python files compile
5. Runs the tests with pytest
6. Builds the Docker image
7. Starts the container and checks with `curl` that the home page responds

If any step fails, the run turns red and the badge above shows "failing".
The pipeline uses no secrets and does not push or deploy anything.

## Configuration
| Variable | Default | Meaning |
|----------|---------|---------|
| `DB_PATH` | `library.db` | Path of the SQLite database file |
| `SECRET_KEY` | `dev-secret-key` | Key Flask uses to sign flash-message cookies |

The database and the `books` table are created automatically on first run.
