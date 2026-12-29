
import pytest
from app import app, create_table
import sqlite3


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test_books.db"

    # Use a separate database for testing
    import app as application
    application.connect_db = lambda: sqlite3.connect(
        str(db_path)
    )

    application.app.config["TESTING"] = True
    application.create_table = create_table

    # Create test table
    conn = sqlite3.connect(str(db_path))
    conn.execute("""
        CREATE TABLE books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER
        )
    """)
    conn.commit()
    conn.close()

    with app.test_client() as test_client:
        yield test_client


def test_get_books(client):
    response = client.get("/books")
    assert response.status_code == 200


def test_add_book(client):
    response = client.post("/books", json={
        "title": "Python Basics",
        "author": "John",
        "year": 2024
    })

    assert response.status_code == 201


def test_get_single_book(client):
    created = client.post("/books", json={
        "title": "Python Basics",
        "author": "John",
        "year": 2024
    })

    book_id = created.get_json()["id"]

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200


def test_update_book(client):
    created = client.post("/books", json={
        "title": "Python Basics",
        "author": "John",
        "year": 2024
    })

    book_id = created.get_json()["id"]

    response = client.put(f"/books/{book_id}", json={
        "title": "Advanced Python",
        "author": "David",
        "year": 2025
    })

    assert response.status_code == 200


def test_delete_book(client):
    created = client.post("/books", json={
        "title": "Python Basics",
        "author": "John",
        "year": 2024
    })

    book_id = created.get_json()["id"]

    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 200


def test_invalid_book(client):
    response = client.post("/books", json={
        "title": "",
        "author": "John",
        "year": "abc"
    })

    assert response.status_code == 400


def test_missing_book(client):
    response = client.get("/books/999")
    assert response.status_code == 404
