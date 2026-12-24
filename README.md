# Task 3 - REST API Development

RESTful API using Python, Flask and SQLite with full CRUD operations for user management.

## Tech Stack
- Python
- Flask
- SQLite

## Installation
pip install flask
python app.py

Server runs at http://127.0.0.1:5000

## API Endpoints

### Create User
POST /users
Body: {"name": "John", "email": "john@example.com"}

### Get All Users
GET /users

### Update User
PUT /users/<id>
Body: {"name": "John Updated", "email": "john@example.com"}

### Delete User
DELETE /users/<id>

## Features
- Full CRUD operations
- SQLite database integration
- JSON request and response handling
- Proper HTTP status codes