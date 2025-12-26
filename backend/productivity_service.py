from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
import os

DATABASE_URL = os.getenv("DB_URL", "postgresql://lifesync:lifesync@localhost:5432/lifesync_db")

app = FastAPI(title="Productivity Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    title = Column(String)
    category = Column(String)
    duration_minutes = Column(Integer)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# Schemas
class CreateTask(BaseModel):
    user_id: int
    title: str
    category: str
    duration_minutes: int

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints
@app.get("/health")
def health():
    return {"status": "ok", "service": "productivity-service"}

@app.post("/tasks")
def create_task(task: CreateTask, db: Session = Depends(get_db)):
    try:
        new_task = Task(
            user_id=task.user_id,
            title=task.title,
            category=task.category,
            duration_minutes=task.duration_minutes
        )
        db.add(new_task)
        db.commit()
        return {"task_id": new_task.id, "title": new_task.title}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/daily-plan/{user_id}")
def get_daily_plan(user_id: int, db: Session = Depends(get_db)):
    tasks = db.query(Task).filter(Task.user_id == user_id).all()
    completed = len([t for t in tasks if t.completed])
    total_focus_hours = sum(t.duration_minutes for t in tasks) / 60
    
    return {
        "user_id": user_id,
        "tasks": len(tasks),
        "completed_today": completed,
        "focus_hours": round(total_focus_hours, 2)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
