from fastapi import FastAPI, Depends
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import sys
import joblib
import pandas as pd
from backend.app.database.connection import engine, Base, SessionLocal
from backend.app.database import models, repository
from backend.app import auth
from backend.app.dependencies import get_current_user


# --------------------------------------------------
# Make the database data folder accessible
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "database",
    "data",
    "raw",
    "processed",
    "yield_prediction_model.pkl"
)


# --------------------------------------------------
# Load trained ML model
# --------------------------------------------------

model = joblib.load(MODEL_PATH)


# --------------------------------------------------
# Create FastAPI application
# --------------------------------------------------
# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AgriMind AI",
    description="AI-powered agricultural yield prediction API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)


# --------------------------------------------------
# Input data model
# --------------------------------------------------

class YieldPredictionRequest(BaseModel):
    rainfall_mm: float
    temperature_c: float
    humidity: float
    nitrogen: float
    phosphorus: float
    potassium: float
    ph_level: float
    fertilizer_kg: float
    previous_yield: float


# --------------------------------------------------
# Home endpoint
# --------------------------------------------------

@app.get("/")
def home():
    return FileResponse(
        "backend/app/frontend/index.html"
    )


# --------------------------------------------------
# Prediction endpoint
# --------------------------------------------------

@app.post("/predict")
def predict_yield(
    data: YieldPredictionRequest,
    current_user=Depends(get_current_user)
):
    # Create features required by the model

    total_nutrients = (
        data.nitrogen
        + data.phosphorus
        + data.potassium
    )

    np_ratio = (
        data.nitrogen
        / (data.phosphorus + 1)
    )

    kn_ratio = (
        data.potassium
        / (data.nitrogen + 1)
    )

    # The model was trained with yield_improvement.
    # For a new prediction we don't know the actual
    # future yield, so use 0 as the initial value.
    yield_improvement = 0

    input_data = pd.DataFrame([{
        "rainfall_mm": data.rainfall_mm,
        "temperature_c": data.temperature_c,
        "humidity": data.humidity,
        "nitrogen": data.nitrogen,
        "phosphorus": data.phosphorus,
        "potassium": data.potassium,
        "ph_level": data.ph_level,
        "fertilizer_kg": data.fertilizer_kg,
        "previous_yield": data.previous_yield,
        "total_nutrients": total_nutrients,
        "np_ratio": np_ratio,
        "kn_ratio": kn_ratio,
        "yield_improvement": yield_improvement
    }])

    # Make prediction
    prediction = model.predict(input_data)

    predicted_yield = round(
        float(prediction[0]),
        2
    )
    db = SessionLocal()

    try:
        repository.create_prediction(
            db=db,
            rainfall_mm=data.rainfall_mm,
            temperature_c=data.temperature_c,
            humidity=data.humidity,
            nitrogen=data.nitrogen,
            phosphorus=data.phosphorus,
            potassium=data.potassium,
            ph_level=data.ph_level,
            fertilizer_kg=data.fertilizer_kg,
            previous_yield=data.previous_yield,
            predicted_yield=predicted_yield
        )

    finally:
        db.close()

    return {
        "predicted_yield_tons_per_hectare": predicted_yield,
        "unit": "tons per hectare"
    }


@app.delete("/predictions")
def clear_predictions(
    current_user=Depends(get_current_user)
):
    db = SessionLocal()

    try:
        db.query(models.Prediction).delete()
        db.commit()

        return {
            "message": "Prediction history cleared successfully"
        }

    finally:
        db.close()
@app.get("/predictions")
def get_predictions(
    current_user=Depends(get_current_user)
):
    db = SessionLocal()

    try:
        predictions = repository.get_predictions(db)
        return predictions
    finally:
        db.close()