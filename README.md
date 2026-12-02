# To-Do API

A simple REST API for managing a to-do list, built with **FastAPI** and **SQLModel**, with data stored in a **SQLite** database.

## Features

- Create, read, update and delete to-dos
- Data is saved in a SQLite file, so it survives server restarts
- Separate models for the stored record (`Todo`) and the data a caller sends (`TodoCreate`)
- Clear 404 errors when a to-do does not exist
- Interactive API docs generated automatically

## Tech Stack

- Python
- FastAPI
- SQLModel (SQLAlchemy + Pydantic)
- SQLite
- Uvicorn

## Endpoints

| Method | Route          | What it does                      |
|--------|----------------|-----------------------------------|
| POST   | `/todos`       | Create a new to-do                |
| GET    | `/todos`       | Get all to-dos                    |
| GET    | `/todos/{id}`  | Get one to-do by its id           |
| PATCH  | `/todos/{id}`  | Update a to-do's title/completed  |
| DELETE | `/todos/{id}`  | Delete a to-do                    |

Example request body for `POST /todos` and `PATCH /todos/{id}`:

```json
{
  "title": "Learn FastAPI",
  "completed": false
}
```

## Project Structure

```
todo-api/
├── main.py       # FastAPI app and routes
├── models.py     # Todo (table) and TodoCreate (input) models
└── database.py   # Database engine, table creation, session handling
```

## Getting Started

1. Clone the repo and go into the folder:
   ```
   git clone https://github.com/<your-username>/todo-api.git
   cd todo-api
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install the packages:
   ```
   pip install fastapi uvicorn sqlmodel
   ```
4. Run the server:
   ```
   uvicorn main:app --reload
   ```
5. Open the interactive docs at http://127.0.0.1:8000/docs

The SQLite database file (`todos.db`) is created automatically the first time the app starts.

## What I Learned

- Building REST routes with FastAPI
- Moving from in-memory storage to a real database with SQLModel
- Using a session per request with dependency injection (`Depends`)
- Separating the database model from the request model

## Next Steps

- Add a React frontend
- Add tests
