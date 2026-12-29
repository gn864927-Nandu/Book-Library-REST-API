
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

# Database connection
def connect_db():
    conn = sqlite3.connect("books.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create books table
def create_table():
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER
        )
    """)
    conn.commit()
    conn.close()


# GET - Display all books
@app.route("/books", methods=["GET"])
def get_books():
    conn = connect_db()
    books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()

    return jsonify([dict(book) for book in books]), 200


# GET - Display one book
@app.route("/books/<int:id>", methods=["GET"])
def get_book(id):
    conn = connect_db()
    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (id,)
    ).fetchone()
    conn.close()

    if book is None:
        return jsonify({"message": "Book not found"}), 404

    return jsonify(dict(book)), 200


# POST - Add a new book
@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "JSON object required"}), 400

    title = data.get("title")
    author = data.get("author")
    year = data.get("year")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"message": "Title is required"}), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({"message": "Author is required"}), 400

    if year is not None:
        if isinstance(year, bool) or not isinstance(year, (int, float)):
            return jsonify({"message": "Year must be a number"}), 400
        if isinstance(year, float) and not year.is_integer():
            return jsonify({"message": "Year must be a whole number"}), 400
        year = int(year)

    conn = connect_db()
    cursor = conn.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (title.strip(), author.strip(), year)
    )
    conn.commit()

    book_id = cursor.lastrowid
    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()
    conn.close()

    return jsonify(dict(book)), 201


# PUT - Update a book
@app.route("/books/<int:id>", methods=["PUT"])
def update_book(id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "JSON object required"}), 400

    title = data.get("title")
    author = data.get("author")
    year = data.get("year")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"message": "Title is required"}), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({"message": "Author is required"}), 400

    if year is not None:
        if isinstance(year, bool) or not isinstance(year, (int, float)):
            return jsonify({"message": "Year must be a number"}), 400
        if isinstance(year, float) and not year.is_integer():
            return jsonify({"message": "Year must be a whole number"}), 400
        year = int(year)

    conn = connect_db()

    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (id,)
    ).fetchone()

    if book is None:
        conn.close()
        return jsonify({"message": "Book not found"}), 404

    conn.execute(
        "UPDATE books SET title=?, author=?, year=? WHERE id=?",
        (title.strip(), author.strip(), year, id)
    )

    conn.commit()

    updated_book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(updated_book)), 200


# DELETE - Delete a book
@app.route("/books/<int:id>", methods=["DELETE"])
def delete_book(id):
    conn = connect_db()

    cursor = conn.execute(
        "DELETE FROM books WHERE id = ?", (id,)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"message": "Book not found"}), 404

    conn.commit()
    conn.close()

    return jsonify({"message": "Book deleted successfully"}), 200


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
