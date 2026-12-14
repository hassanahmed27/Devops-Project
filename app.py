"""Flask routes for the Library Management System."""
import os

from flask import Flask, flash, redirect, render_template, request, url_for

import database

app = Flask(__name__)
# flash() stores messages in a signed cookie, so Flask needs a secret key.
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")


def show_home(status_code=200, query=""):
    """Render the home page with the book list (or search results) and counts."""
    if query:
        books = database.search_books(query)
    else:
        books = database.get_all_books()
    stats = database.get_stats()
    return render_template("index.html", books=books, stats=stats, query=query), status_code


@app.route("/")
def index():
    # The search box sends ?q=... in the URL (a GET request, nothing is changed).
    query = request.args.get("q", "").strip()
    return show_home(query=query)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if not title or not author:
        flash("Title and author are both required.", "error")
        return show_home(400)

    database.add_book(title, author)
    flash(f'Book "{title}" added.', "success")
    return redirect(url_for("index"))


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete(book_id):
    if not database.delete_book(book_id):
        flash("Only available books can be deleted. Return the book first.", "error")
        return show_home(400)

    flash("Book deleted.", "success")
    return redirect(url_for("index"))


@app.route("/issue/<int:book_id>", methods=["POST"])
def issue(book_id):
    borrower = request.form.get("borrower", "").strip()

    if not borrower:
        flash("Borrower name is required to issue a book.", "error")
        return show_home(400)

    if not database.issue_book(book_id, borrower):
        flash("This book is already issued.", "error")
        return show_home(400)

    flash(f"Book issued to {borrower}.", "success")
    return redirect(url_for("index"))


@app.route("/return/<int:book_id>", methods=["POST"])
def return_book(book_id):
    if not database.return_book(book_id):
        flash("This book is not issued.", "error")
        return show_home(400)

    flash("Book returned.", "success")
    return redirect(url_for("index"))


# Create the table when this file is loaded, so the database exists on first run.
database.init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
