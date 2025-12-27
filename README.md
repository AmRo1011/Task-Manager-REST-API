# Task Manager REST API

A simple REST API for managing tasks built with FastAPI and SQLite.

## Features

- Create tasks
- List all tasks
- Health check endpoint
- SQLite database with automatic table creation
- Docker support

## Project Structure

```
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and routes
│   ├── database.py      # Database configuration
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   └── crud.py          # Database operations
├── Dockerfile
├── requirements.txt
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check endpoint |
| GET | `/tasks` | List all tasks |
| POST | `/tasks` | Create a new task |

## Running Locally

### Prerequisites

- Python 3.11+

### Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/macOS:
     ```bash
     source venv/bin/activate
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. Access the API at `http://localhost:8000`

6. View API documentation at `http://localhost:8000/docs`

## Running with Docker

### Build the Docker image

```bash
docker build -t task-manager-api .
```

### Run the container

```bash
docker run -p 8000:8000 task-manager-api
```

The API will be available at `http://localhost:8000`

## Example Usage

### Create a task

```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "My first task", "completed": false}'
```

### List all tasks

```bash
curl "http://localhost:8000/tasks"
```

### Health check

```bash
curl "http://localhost:8000/health"
```

## Tech Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **SQLite** - Database
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server
