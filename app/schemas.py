from pydantic import BaseModel
from typing import Optional


class TaskBase(BaseModel):
    """Base schema for task data."""
    title: str
    completed: Optional[bool] = False


class TaskCreate(TaskBase):
    """Schema for creating a new task."""
    pass


class TaskResponse(TaskBase):
    """Schema for task response with id."""
    id: int

    class Config:
        from_attributes = True


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str
    service: str
