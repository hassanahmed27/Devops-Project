"""Tests for the Library Management System. Each test gets its own empty database."""
import os
import sqlite3
import tempfile

# app.py creates the database when it is imported, so point DB_PATH to a
# temporary folder first. This keeps the real library.db untouched.
os.environ["DB_PATH"] = os.path.join(tempfile.gettempdir(), "library_import_test.db")

import pytest  # noqa: E402

import database  # noqa: E402
from app import app  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    # A fresh, empty database file for every test.
    monkeypatch.setenv("DB_PATH", str(tmp_path / "test.db"))
    database.init_db()
    app.config["TESTING"] = True
    return app.test_client()


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Library Management System" in response.data


def test_add_book(client):
    response = client.post(
        "/add",
        data={"title": "Clean Code", "author": "Robert Martin"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Clean Code" in response.data
    assert b"Available" in response.data
    assert b'Book &#34;Clean Code&#34; added.' in response.data  # success flash


def test_empty_state_shown(client):
    response = client.get("/")
    assert b"No books yet." in response.data


def test_summary_counts(client):
    database.add_book("Book One", "Author A")
    database.add_book("Book Two", "Author B")
    assert database.get_stats() == {"total": 2, "available": 2, "issued": 0}


def test_empty_title_rejected(client):
    response = client.post("/add", data={"title": "", "author": "Someone"})
    assert response.status_code == 200  # BROKEN ON PURPOSE to show CI failing    assert b"Title and author are both required." in response.data
    assert database.get_all_books() == []


def test_delete_book(client):
    database.add_book("Temp Book", "Temp Author")
    book_id = database.get_all_books()[0]["id"]

    response = client.post(f"/delete/{book_id}", follow_redirects=True)
    assert response.status_code == 200
    assert b"Book deleted." in response.data
    assert database.get_all_books() == []


# ---------- Issue / return ----------

def add_one_book():
    """Helper: add one book and return its id."""
    database.add_book("Dune", "Frank Herbert")
    return database.get_all_books()[0]["id"]


def test_issue_book(client):
    book_id = add_one_book()
    response = client.post(
        f"/issue/{book_id}", data={"borrower": "Ali"}, follow_redirects=True
    )
    assert response.status_code == 200
    assert b"Book issued to Ali." in response.data

    book = database.get_all_books()[0]
    assert book["status"] == "Issued"
    assert book["borrower"] == "Ali"
    assert database.get_stats()["issued"] == 1


def test_issue_requires_borrower(client):
    book_id = add_one_book()
    response = client.post(f"/issue/{book_id}", data={"borrower": "   "})
    assert response.status_code == 400
    assert b"Borrower name is required" in response.data
    assert database.get_all_books()[0]["status"] == "Available"


def test_cannot_issue_already_issued_book(client):
    book_id = add_one_book()
    client.post(f"/issue/{book_id}", data={"borrower": "Ali"})

    response = client.post(f"/issue/{book_id}", data={"borrower": "Sara"})
    assert response.status_code == 400
    assert b"already issued" in response.data
    assert database.get_all_books()[0]["borrower"] == "Ali"  # unchanged


def test_return_book(client):
    book_id = add_one_book()
    client.post(f"/issue/{book_id}", data={"borrower": "Ali"})

    response = client.post(f"/return/{book_id}", follow_redirects=True)
    assert response.status_code == 200
    assert b"Book returned." in response.data

    book = database.get_all_books()[0]
    assert book["status"] == "Available"
    assert book["borrower"] is None


def test_cannot_delete_issued_book(client):
    book_id = add_one_book()
    client.post(f"/issue/{book_id}", data={"borrower": "Ali"})

    response = client.post(f"/delete/{book_id}")
    assert response.status_code == 400
    assert b"Only available books can be deleted" in response.data
    assert len(database.get_all_books()) == 1  # still there


def test_old_database_gets_borrower_column(tmp_path, monkeypatch):
    # Build a database the Milestone 1 way: no borrower column.
    db_file = tmp_path / "old.db"
    conn = sqlite3.connect(db_file)
    conn.execute(
        "CREATE TABLE books (id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "title TEXT NOT NULL, author TEXT NOT NULL, "
        "status TEXT NOT NULL DEFAULT 'Available')"
    )
    conn.execute("INSERT INTO books (title, author) VALUES ('Old Book', 'Old Author')")
    conn.commit()
    conn.close()

    monkeypatch.setenv("DB_PATH", str(db_file))
    database.init_db()  # should add the column without losing data

    books = database.get_all_books()
    assert books[0]["title"] == "Old Book"
    assert books[0]["borrower"] is None


# ---------- Search ----------

def add_search_books():
    database.add_book("Clean Code", "Robert Martin")
    database.add_book("Dune", "Frank Herbert")


# We check the table cell (<td>...</td>), because "Clean Code" also appears
# in the add form's placeholder text.

def test_search_by_title(client):
    add_search_books()
    response = client.get("/?q=clean")
    assert b"<td>Clean Code</td>" in response.data
    assert b"<td>Dune</td>" not in response.data


def test_search_by_author_case_insensitive(client):
    add_search_books()
    response = client.get("/?q=HERBERT")
    assert b"<td>Dune</td>" in response.data
    assert b"<td>Clean Code</td>" not in response.data


def test_search_shows_clear_link(client):
    add_search_books()
    response = client.get("/?q=dune")
    assert b"Clear" in response.data


def test_search_no_match(client):
    add_search_books()
    response = client.get("/?q=zzzz")
    assert response.status_code == 200
    assert b"No books match" in response.data


def test_search_is_safe_from_sql_injection(client):
    add_search_books()
    # If SQL were built with string joining, this could break the query.
    response = client.get("/?q=' OR 1=1 --")
    assert response.status_code == 200
    assert b"No books match" in response.data
    assert len(database.get_all_books()) == 2
