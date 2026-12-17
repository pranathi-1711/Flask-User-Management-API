# Flask User Management REST API

## Overview
A REST API built using Python and Flask to manage user data through HTTP methods.

## Features
- Retrieve all users (GET)
- Retrieve a user by ID (GET)
- Add new users (POST)
- Update existing users (PUT)
- Delete users (DELETE)
- JSON request and response handling
- Error handling for users that do not exist

## Technologies Used
- Python 3
- Flask
- REST API
- HTTP Methods
- JSON

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/users` | Get all users |
| GET | `/users/<user_id>` | Get a specific user |
| POST | `/users` | Add a new user |
| PUT | `/users/<user_id>` | Update a user |
| DELETE | `/users/<user_id>` | Delete a user |

## How to Run

1. Install Python.
2. Install Flask:

   `py -m pip install flask`

3. Run the application:

   `py app.py`

4. Open `http://127.0.0.1:5000/users` in your browser.

## Storage
User details are stored in a Python dictionary (in-memory storage). Data resets when the application restarts.

## Learning Outcomes
- Understanding REST API fundamentals.
- Working with HTTP methods.
- Creating API endpoints using Flask.
- Handling JSON data.
- Using HTTP status codes.
- Testing APIs using PowerShell.

## Internship
Elevate Labs – Python Development Internship