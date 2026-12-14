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
    """Create the books table, and add new columns to an old database."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available',
            borrower TEXT
        )
        """
    )

    # Simple migration: a database made in Milestone 1 has no borrower column.
    # PRAGMA table_info lists the existing columns; we add borrower only if missing,
    # so old books are kept and nothing breaks.
    columns = [row["name"] for row in conn.execute("PRAGMA table_info(books)")]
    if "borrower" not in columns:
        conn.execute("ALTER TABLE books ADD COLUMN borrower TEXT")

    conn.commit()
    conn.close()


def get_all_books():
    conn = get_connection()
    books = conn.execute("SELECT * FROM books ORDER BY id").fetchall()
    conn.close()
    return books


def search_books(query):
    """Find books whose title or author contains the query (case insensitive)."""
    pattern = "%" + query.lower() + "%"  # % means "any text" in LIKE
    conn = get_connection()
    books = conn.execute(
        "SELECT * FROM books WHERE LOWER(title) LIKE ? OR LOWER(author) LIKE ? ORDER BY id",
        (pattern, pattern),
    ).fetchall()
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
    """Delete a book only if it is Available. Returns True if a row was deleted."""
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM books WHERE id = ? AND status = ?", (book_id, "Available")
    )
    conn.commit()
    conn.close()
    return cursor.rowcount == 1


def issue_book(book_id, borrower):
    """Issue an Available book. Returns False if it was already issued or missing."""
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE books SET status = ?, borrower = ? WHERE id = ? AND status = ?",
        ("Issued", borrower, book_id, "Available"),
    )
    conn.commit()
    conn.close()
    return cursor.rowcount == 1


def return_book(book_id):
    """Return an Issued book. Returns False if it was not issued."""
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE books SET status = ?, borrower = NULL WHERE id = ? AND status = ?",
        ("Available", book_id, "Issued"),
    )
    conn.commit()
    conn.close()
    return cursor.rowcount == 1
