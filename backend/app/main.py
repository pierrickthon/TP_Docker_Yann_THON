from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import Base, Task
from app.database import SessionLocal, engine
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import threading
import time

Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS pour permettre au frontend d’appeler l’API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- Pydantic models ----------

class TaskCreate(BaseModel):
    title: str
    description: str = ""
    owner: str

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None

# ---------- API ----------

@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(
        title=task.title,
        description=task.description,
        owner=task.owner,
        created_at=datetime.utcnow()
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@app.get("/tasks")
def get_tasks(owner: str, db: Session = Depends(get_db)):
    return (
        db.query(Task)
        .filter(Task.owner == owner)
        .order_by(Task.created_at.desc())
        .all()
    )


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.title is not None:
        db_task.title = task.title
    if task.description is not None:
        db_task.description = task.description

    db.commit()
    return db_task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(db_task)
    db.commit()
    return {"message": "Deleted"}

# ---------- Notifications ----------

def reminder_loop():
    while True:
        db = SessionLocal()
        try:
            now = datetime.utcnow()
            tasks = db.query(Task).all()
            for t in tasks:
                if t.due_date and t.due_date < now:
                    print(f"[REMINDER] Task '{t.title}' (owner: {t.owner}) is overdue!")
        except Exception as e:
            print(f"[REMINDER ERROR] {e}")
        finally:
            db.close()
        time.sleep(60)


@app.on_event("startup")
def start_reminder():
    thread = threading.Thread(target=reminder_loop, daemon=True)
    thread.start()
