"""Tests for the Library Management System. Each test gets its own empty database."""
import os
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
    assert response.status_code == 400
    assert b"Title and author are both required." in response.data
    assert database.get_all_books() == []


def test_delete_book(client):
    database.add_book("Temp Book", "Temp Author")
    book_id = database.get_all_books()[0]["id"]

    response = client.post(f"/delete/{book_id}", follow_redirects=True)
    assert response.status_code == 200
    assert b"Book deleted." in response.data
    assert database.get_all_books() == []
