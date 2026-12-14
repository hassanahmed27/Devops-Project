"""Flask routes for the Library Management System."""
from flask import Flask, redirect, render_template, request, url_for

import database

app = Flask(__name__)


@app.route("/")
def index():
    books = database.get_all_books()
    return render_template("index.html", books=books)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if not title or not author:
        books = database.get_all_books()
        error = "Title and author are both required."
        return render_template("index.html", books=books, error=error), 400

    database.add_book(title, author)
    return redirect(url_for("index"))


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete(book_id):
    database.delete_book(book_id)
    return redirect(url_for("index"))


# Create the table when this file is loaded, so the database exists on first run.
database.init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
