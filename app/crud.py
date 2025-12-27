from sqlalchemy.orm import Session

from . import models, schemas


def get_tasks(db: Session):
    """Retrieve all tasks from the database."""
    return db.query(models.Task).all()


def create_task(db: Session, task: schemas.TaskCreate):
    """Create a new task in the database."""
    db_task = models.Task(title=task.title, completed=task.completed)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task
