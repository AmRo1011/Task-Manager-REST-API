from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List

from . import crud, models, schemas
from .database import engine, get_db

# Create database tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="A simple REST API for managing tasks",
    version="1.0.0"
)


@app.get("/health", response_model=schemas.HealthResponse)
def health_check():
    """Health check endpoint returning service status."""
    return {"status": "healthy", "service": "task-manager"}


@app.get("/tasks", response_model=List[schemas.TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    """List all tasks."""
    tasks = crud.get_tasks(db)
    return tasks


@app.post("/tasks", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Create a new task."""
    return crud.create_task(db=db, task=task)
