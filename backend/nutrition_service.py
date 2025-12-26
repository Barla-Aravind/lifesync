from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
from kafka import KafkaProducer
import json
import os

DATABASE_URL = os.getenv("DB_URL", "postgresql://lifesync:lifesync@localhost:5432/lifesync_db")
KAFKA_BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")

app = FastAPI(title="Nutrition Service")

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
class MealLog(Base):
    __tablename__ = "meal_logs"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    meal_name = Column(String)
    protein_grams = Column(Float)
    carbs_grams = Column(Float)
    fats_grams = Column(Float)
    meal_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# Schemas
class CreateMeal(BaseModel):
    user_id: int
    meal_name: str
    protein_grams: float
    carbs_grams: float
    fats_grams: float
    meal_date: datetime

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints
@app.get("/health")
def health():
    return {"status": "ok", "service": "nutrition-service"}

@app.post("/meal-logs")
def log_meal(meal: CreateMeal, db: Session = Depends(get_db)):
    try:
        new_meal = MealLog(
            user_id=meal.user_id,
            meal_name=meal.meal_name,
            protein_grams=meal.protein_grams,
            carbs_grams=meal.carbs_grams,
            fats_grams=meal.fats_grams,
            meal_date=meal.meal_date
        )
        db.add(new_meal)
        db.commit()
        
        calories = (meal.protein_grams * 4) + (meal.carbs_grams * 4) + (meal.fats_grams * 9)
        
        kafka_producer.send("meal_logged", {
            "meal_id": new_meal.id,
            "user_id": meal.user_id,
            "meal_name": meal.meal_name,
            "calories": round(calories, 2),
            "timestamp": datetime.utcnow().isoformat()
        })
        
        return {"meal_id": new_meal.id, "calories": round(calories, 2)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/daily-summary/{user_id}")
def get_daily_summary(user_id: int, db: Session = Depends(get_db)):
    try:
        meals = db.query(MealLog).filter(MealLog.user_id == user_id).all()
        
        total_protein = sum(m.protein_grams for m in meals)
        total_carbs = sum(m.carbs_grams for m in meals)
        total_fats = sum(m.fats_grams for m in meals)
        total_calories = (total_protein * 4) + (total_carbs * 4) + (total_fats * 9)
        
        return {
            "user_id": user_id,
            "meals_today": len(meals),
            "protein": round(total_protein, 2),
            "carbs": round(total_carbs, 2),
            "fats": round(total_fats, 2),
            "calories": round(total_calories, 2)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
