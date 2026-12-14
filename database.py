"""All SQLite code for the Library Management System lives here."""
import os
import sqlite3


def get_db_path():
    # Read the path every time, so tests and Docker can change it with DB_PATH.
    return os.environ.get("DB_PATH", "library.db")


def get_connection():
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row  # lets us use book["title"] instead of book[1]
    return conn


def init_db():
    """Create the books table if it does not exist yet."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available'
        )
        """
    )
    conn.commit()
    conn.close()


def get_all_books():
    conn = get_connection()
    books = conn.execute("SELECT * FROM books ORDER BY id").fetchall()
    conn.close()
    return books


def get_stats():
    """Return a dict with total, available and issued book counts."""
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    available = conn.execute(
        "SELECT COUNT(*) FROM books WHERE status = ?", ("Available",)
    ).fetchone()[0]
    conn.close()
    return {"total": total, "available": available, "issued": total - available}


def add_book(title, author):
    conn = get_connection()
    # The ? placeholders keep user input separate from SQL (no SQL injection).
    conn.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
    conn.commit()
    conn.close()


def delete_book(book_id):
    conn = get_connection()
    conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
