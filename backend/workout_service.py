from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
from kafka import KafkaProducer
import json
import os

DATABASE_URL = os.getenv("DB_URL", "postgresql://lifesync:lifesync@localhost:5432/lifesync_db")
KAFKA_BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")

app = FastAPI(title="Workout Service")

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

kafka_producer = KafkaProducer(
    bootstrap_servers=[KAFKA_BROKER],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Models
class WorkoutSession(Base):
    __tablename__ = "workout_sessions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    session_date = Column(DateTime, default=datetime.utcnow)
    duration_minutes = Column(Integer, default=0)
    total_volume = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

class SetLog(Base):
    __tablename__ = "set_logs"
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer)
    exercise_name = Column(String)
    reps = Column(Integer)
    weight = Column(Float)
    rpe = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# Schemas
class CreateSession(BaseModel):
    user_id: int
    workout_date: datetime = datetime.utcnow()

class LogSet(BaseModel):
    exercise_name: str
    reps: int
    weight: float
    rpe: int

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints
@app.get("/health")
def health():
    return {"status": "ok", "service": "workout-service"}

@app.post("/sessions")
def create_session(session: CreateSession, db: Session = Depends(get_db)):
    try:
        new_session = WorkoutSession(
            user_id=session.user_id,
            session_date=session.workout_date
        )
        db.add(new_session)
        db.commit()
        db.refresh(new_session)
        
        kafka_producer.send("workout.logged", {
            "session_id": new_session.id,
            "user_id": new_session.user_id,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        return {"session_id": new_session.id, "user_id": new_session.user_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/sessions/{session_id}/sets")
def log_set(session_id: int, set_log: LogSet, db: Session = Depends(get_db)):
    try:
        new_set = SetLog(
            session_id=session_id,
            exercise_name=set_log.exercise_name,
            reps=set_log.reps,
            weight=set_log.weight,
            rpe=set_log.rpe
        )
        db.add(new_set)
        db.commit()
        
        # Update session total volume
        session = db.query(WorkoutSession).filter(WorkoutSession.id == session_id).first()
        session.total_volume += (set_log.weight * set_log.reps)
        db.commit()
        
        kafka_producer.send("workout.logged", {
            "set_id": new_set.id,
            "session_id": session_id,
            "exercise": set_log.exercise_name,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        return {"set_id": new_set.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/exercises")
def get_exercises():
    return {
        "exercises": [
            {"name": "Bench Press", "muscle": "Chest"},
            {"name": "Squats", "muscle": "Legs"},
            {"name": "Deadlift", "muscle": "Back"},
            {"name": "Bicep Curls", "muscle": "Arms"},
            {"name": "Lat Pulldown", "muscle": "Back"},
        ]
    }

@app.get("/user/{user_id}/sessions")
def get_user_sessions(user_id: int, db: Session = Depends(get_db)):
    sessions = db.query(WorkoutSession).filter(WorkoutSession.user_id == user_id).all()
    return {"sessions": sessions}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
