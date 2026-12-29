
# Book Library REST API

## Project Description

The Book Library REST API is a Python backend
application developed using Flask and SQLite.

It allows users to manage book records using
CRUD operations.

## Features

- Add new books
- View all books
- View individual books
- Update book details
- Delete book records
- Input validation
- Error handling
- Automated testing using pytest

## Technologies Used

- Python
- Flask
- SQLite
- Pytest

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /books | Get all books |
| GET | /books/1 | Get one book |
| POST | /books | Add a book |
| PUT | /books/1 | Update a book |
| DELETE | /books/1 | Delete a book |

## Example POST Request

{
    "title": "Python Basics",
    "author": "John",
    "year": 2024
}

## Example Response

{
    "id": 1,
    "title": "Python Basics",
    "author": "John",
    "year": 2024
}

## Installation

Install the required packages:

pip install -r requirements.txt

## Run the Application

python app.py

## Run Tests

pytest -v

## Author

Python Developer
