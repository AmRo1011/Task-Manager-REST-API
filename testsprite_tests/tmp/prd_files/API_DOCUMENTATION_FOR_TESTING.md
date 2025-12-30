# Task Manager REST API - Complete Documentation for Testing

## 🎯 Overview

This is a **Task Manager REST API** built with **FastAPI** and **SQLite**.
- **Base URL:** `http://localhost:8000`
- **API Docs (Swagger):** `http://localhost:8000/docs`

---

## 📦 Technology Stack

| Component | Technology |
|-----------|------------|
| Framework | FastAPI (Python) |
| Database | SQLite (file: `tasks.db`) |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Server | Uvicorn |

---

## 🔌 API Endpoints

### 1️⃣ GET `/` - Root Endpoint (API Info)

**Description:** Returns API information and available endpoints.

**Request:**
```http
GET http://localhost:8000/
Content-Type: application/json
```

**Response (200 OK):**
```json
{
    "status": "success",
    "message": "Task Manager API is running",
    "data": {
        "version": "1.0.0",
        "endpoints": {
            "health": "GET /health",
            "list_tasks": "GET /tasks",
            "create_task": "POST /tasks"
        }
    }
}
```

---

### 2️⃣ POST `/` - Root POST Endpoint

**Description:** Returns guidance message to use correct endpoint.

**Request:**
```http
POST http://localhost:8000/
Content-Type: application/json
```

**Response (200 OK):**
```json
{
    "status": "error",
    "message": "Use POST /tasks to create a task",
    "data": null
}
```

---

### 3️⃣ GET `/health` - Health Check

**Description:** Returns service health status.

**Request:**
```http
GET http://localhost:8000/health
```

**Response (200 OK):**
```json
{
    "status": "healthy",
    "service": "task-manager"
}
```

---

### 4️⃣ GET `/tasks` - List All Tasks

**Description:** Returns all tasks from the database.

**Request:**
```http
GET http://localhost:8000/tasks
```

**Response (200 OK) - Empty:**
```json
[]
```

**Response (200 OK) - With Tasks:**
```json
[
    {
        "id": 1,
        "title": "My first task",
        "completed": false
    },
    {
        "id": 2,
        "title": "Completed task",
        "completed": true
    }
]
```

---

### 5️⃣ POST `/tasks` - Create New Task

**Description:** Creates a new task in the database.

**Request:**
```http
POST http://localhost:8000/tasks
Content-Type: application/json

{
    "title": "My first task",
    "completed": false
}
```

**Request Body Schema:**

| Field | Type | Required | Default | Validation |
|-------|------|----------|---------|------------|
| `title` | string | ✅ Yes | - | Cannot be empty or whitespace-only |
| `completed` | boolean | ❌ No | `false` | - |

**Response (201 Created):**
```json
{
    "id": 1,
    "title": "My first task",
    "completed": false
}
```

---

## ⚠️ Error Responses

### 400 Bad Request - Empty Title
```http
POST http://localhost:8000/tasks
Content-Type: application/json

{"title": "", "completed": false}
```

**Response (400):**
```json
{
    "detail": ["title: Value error, Title cannot be empty"]
}
```

---

### 400 Bad Request - Whitespace-only Title
```http
POST http://localhost:8000/tasks
Content-Type: application/json

{"title": "   ", "completed": false}
```

**Response (400):**
```json
{
    "detail": ["title: Value error, Title cannot be empty"]
}
```

---

### 400 Bad Request - Missing Title
```http
POST http://localhost:8000/tasks
Content-Type: application/json

{"completed": false}
```

**Response (400):**
```json
{
    "detail": ["title: Field required"]
}
```

---

### 400 Bad Request - Invalid JSON
```http
POST http://localhost:8000/tasks
Content-Type: application/json

{invalid json}
```

**Response (400):**
```json
{
    "detail": "Invalid JSON payload"
}
```

---

### 404 Not Found - Non-existent Endpoint
```http
GET http://localhost:8000/nonexistent
```

**Response (404):**
```json
{
    "detail": "Not Found"
}
```

---

## 📊 Data Models

### Task Model (Database)

```python
class Task:
    id: int          # Primary key, auto-increment
    title: str       # Task title (required)
    completed: bool  # Completion status (default: false)
```

### TaskCreate Schema (Request Body)

```json
{
    "title": "string (required, non-empty)",
    "completed": "boolean (optional, default: false)"
}
```

### TaskResponse Schema (Response Body)

```json
{
    "id": "integer",
    "title": "string",
    "completed": "boolean"
}
```

### HealthResponse Schema

```json
{
    "status": "string",
    "service": "string"
}
```

---

## 🧪 Test Scenarios

### ✅ Positive Test Cases

| # | Test Case | Method | Endpoint | Request Body | Expected Status | Expected Response |
|---|-----------|--------|----------|--------------|-----------------|-------------------|
| 1 | Get API Info | GET | `/` | - | 200 | API info with version 1.0.0 |
| 2 | Health Check | GET | `/health` | - | 200 | `{"status": "healthy", "service": "task-manager"}` |
| 3 | List Tasks (empty) | GET | `/tasks` | - | 200 | `[]` |
| 4 | Create Task | POST | `/tasks` | `{"title": "Test", "completed": false}` | 201 | Task with id |
| 5 | Create Task (no completed) | POST | `/tasks` | `{"title": "Test"}` | 201 | Task with completed=false |
| 6 | Create Completed Task | POST | `/tasks` | `{"title": "Done", "completed": true}` | 201 | Task with completed=true |
| 7 | List Tasks (after creation) | GET | `/tasks` | - | 200 | Array with tasks |
| 8 | Long Title (1000 chars) | POST | `/tasks` | `{"title": "A"*1000}` | 201 | Task created |
| 9 | Unicode Title (Arabic) | POST | `/tasks` | `{"title": "مهمة عربية"}` | 201 | Task with Arabic title |
| 10 | Special Characters | POST | `/tasks` | `{"title": "Task @#$%^&*()"}` | 201 | Task created |

### ❌ Negative Test Cases

| # | Test Case | Method | Endpoint | Request Body | Expected Status | Expected Error |
|---|-----------|--------|----------|--------------|-----------------|----------------|
| 1 | Empty Title | POST | `/tasks` | `{"title": ""}` | 400 | Title cannot be empty |
| 2 | Whitespace Title | POST | `/tasks` | `{"title": "   "}` | 400 | Title cannot be empty |
| 3 | Missing Title | POST | `/tasks` | `{"completed": false}` | 400 | Field required |
| 4 | Invalid JSON | POST | `/tasks` | `{invalid}` | 400 | Invalid JSON payload |
| 5 | Empty Body | POST | `/tasks` | (empty) | 400 | Error |
| 6 | Non-existent Endpoint | GET | `/unknown` | - | 404 | Not Found |
| 7 | Wrong Method | DELETE | `/tasks` | - | 405 | Method Not Allowed |
| 8 | Wrong Content-Type | POST | `/tasks` | plain text | 400 | Error |

---

## 🔄 Complete Test Workflow

### Step 1: Verify API is Running
```
GET /health
Expected: 200 OK with {"status": "healthy"}
```

### Step 2: Check Initial State
```
GET /tasks
Expected: 200 OK with [] or existing tasks
Save: initial_count = response.length
```

### Step 3: Create New Task
```
POST /tasks
Body: {"title": "Workflow Test Task", "completed": false}
Expected: 201 Created
Save: new_task_id = response.id
```

### Step 4: Verify Task Created
```
GET /tasks
Expected: 200 OK
Verify: response.length > initial_count
Verify: Task with new_task_id exists
```

### Step 5: Create Completed Task
```
POST /tasks
Body: {"title": "Completed Task", "completed": true}
Expected: 201 Created
Verify: response.completed === true
```

### Step 6: Final Verification
```
GET /tasks
Expected: 200 OK with all created tasks
```

---

## 🛠️ cURL Commands for Testing

### Health Check
```bash
curl -X GET "http://localhost:8000/health"
```

### List All Tasks
```bash
curl -X GET "http://localhost:8000/tasks"
```

### Create Task
```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "My first task", "completed": false}'
```

### Create Task (Title Only)
```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "Task with default completed"}'
```

### Test Empty Title (Should Fail)
```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "", "completed": false}'
```

### Test Missing Title (Should Fail)
```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"completed": false}'
```

---

## 📁 Project Structure

```
Task Manager REST API/
├── app/
│   ├── __init__.py          # Package init
│   ├── main.py              # FastAPI app & routes
│   ├── database.py          # SQLite connection
│   ├── models.py            # SQLAlchemy Task model
│   ├── schemas.py           # Pydantic validation schemas
│   └── crud.py              # Database operations
├── tasks.db                 # SQLite database file
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker configuration
├── test_api.py              # Python test script
└── README.md                # Project documentation
```

---

## 🚀 Running the API

### Prerequisites
- Python 3.11+
- pip

### Start the Server
```bash
cd "d:\Task Manager REST API"
.\venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

### Access Points
- **API:** http://localhost:8000
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 💡 Key Points for Testing

1. **Status Codes:**
   - `200 OK` - Successful GET requests
   - `201 Created` - Successful POST /tasks
   - `400 Bad Request` - Validation errors
   - `404 Not Found` - Non-existent endpoints
   - `405 Method Not Allowed` - Wrong HTTP method

2. **Title Validation:**
   - Cannot be empty string
   - Cannot be whitespace-only (gets trimmed)
   - Required field

3. **Completed Field:**
   - Optional (defaults to `false`)
   - Boolean type

4. **ID:**
   - Auto-generated
   - Integer
   - Auto-increment

---

## 📝 Notes for TestSpirit MCP Tool

When creating tests with TestSpirit, ensure:

1. **Base URL Configuration:** `http://localhost:8000`
2. **Headers:** Always include `Content-Type: application/json` for POST requests
3. **Assertions:**
   - Check status codes
   - Validate response body structure
   - Verify field values
4. **Test Order:** Run in sequence for workflow tests
5. **Cleanup:** Consider database state between tests

---

*Generated: 2025-12-30*
*API Version: 1.0.0*
