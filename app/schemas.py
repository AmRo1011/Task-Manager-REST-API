from pydantic import BaseModel, field_validator
from typing import Optional


class TaskBase(BaseModel):
    """Base schema for task data."""
    title: str
    completed: Optional[bool] = False

    @field_validator('title')
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()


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
