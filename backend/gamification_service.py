from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
import os
import json

DATABASE_URL = os.getenv("DB_URL", "postgresql://lifesync:lifesync@localhost:5432/lifesync_db")

app = FastAPI(title="Gamification Service")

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
class UserGamification(Base):
    __tablename__ = "user_gamification"
    user_id = Column(Integer, primary_key=True)
    total_xp = Column(Integer, default=0)
    level = Column(Integer, default=1)
    rank = Column(String, default="Novice Developer")
    current_streak = Column(Integer, default=0)
    badges = Column(String, default="[]")
    updated_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# Schemas
class AwardXP(BaseModel):
    activity: str
    xp_points: int

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

RANKS = ["Novice Developer", "Junior Data Engineer", "Mid-Level Engineer", "Senior Architect", "Tech Lead"]

def get_rank(xp: int) -> str:
    levels = [0, 500, 1500, 3000, 5000]
    for i, level in enumerate(levels):
        if xp < level:
            return RANKS[max(0, i - 1)]
    return RANKS[-1]

# Endpoints
@app.get("/health")
def health():
    return {"status": "ok", "service": "gamification-service"}

@app.post("/user/{user_id}/award-xp")
def award_xp(user_id: int, award: AwardXP, db: Session = Depends(get_db)):
    try:
        user_gam = db.query(UserGamification).filter(UserGamification.user_id == user_id).first()
        
        if not user_gam:
            user_gam = UserGamification(user_id=user_id)
            db.add(user_gam)
        
        user_gam.total_xp += award.xp_points
        user_gam.level = max(1, user_gam.total_xp // 500)
        user_gam.rank = get_rank(user_gam.total_xp)
        user_gam.updated_at = datetime.utcnow()
        
        db.commit()
        
        return {"xp_awarded": award.xp_points, "total_xp": user_gam.total_xp, "level": user_gam.level}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/user/{user_id}/rpg-state")
def get_rpg_state(user_id: int, db: Session = Depends(get_db)):
    user_gam = db.query(UserGamification).filter(UserGamification.user_id == user_id).first()
    
    if not user_gam:
        user_gam = UserGamification(user_id=user_id)
        db.add(user_gam)
        db.commit()
    
    return {
        "user_id": user_id,
        "total_xp": user_gam.total_xp,
        "level": user_gam.level,
        "rank": user_gam.rank,
        "current_streak": user_gam.current_streak,
        "energy_level": 7
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
