"""Flask routes for the Library Management System."""
import os

from flask import Flask, flash, redirect, render_template, request, url_for

import database

app = Flask(__name__)
# flash() stores messages in a signed cookie, so Flask needs a secret key.
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")


def show_home(status_code=200):
    """Render the home page with the book list and summary counts."""
    books = database.get_all_books()
    stats = database.get_stats()
    return render_template("index.html", books=books, stats=stats), status_code


@app.route("/")
def index():
    return show_home()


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
    database.delete_book(book_id)
    flash("Book deleted.", "success")
    return redirect(url_for("index"))


# Create the table when this file is loaded, so the database exists on first run.
database.init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
