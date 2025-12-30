from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.orm import Session
from typing import List
import json

from . import crud, models, schemas
from .database import engine, get_db

# Create database tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="A simple REST API for managing tasks",
    version="1.0.0"
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors with proper 400 response."""
    errors = exc.errors()
    error_messages = []
    for error in errors:
        if error['type'] == 'json_invalid':
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": "Invalid JSON payload"}
            )
        field = error['loc'][-1] if error['loc'] else 'unknown'
        msg = error['msg']
        error_messages.append(f"{field}: {msg}")
    
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": error_messages}
    )


@app.get("/")
def root():
    """Root endpoint - API information."""
    return {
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


@app.post("/")
def root_post():
    """Root POST endpoint - redirects to /tasks info."""
    return {
        "status": "error",
        "message": "Use POST /tasks to create a task",
        "data": None
    }


@app.get("/health", response_model=schemas.HealthResponse)
def health_check():
    """Health check endpoint returning service status."""
    return {"status": "healthy", "service": "task-manager"}


@app.get("/tasks", response_model=List[schemas.TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    """List all tasks."""
    tasks = crud.get_tasks(db)
    return tasks


@app.post("/tasks", response_model=schemas.TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Create a new task."""
    return crud.create_task(db=db, task=task)
