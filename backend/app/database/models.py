from sqlalchemy import Column, Integer, Float, DateTime, String
from datetime import datetime

from .connection import Base


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    rainfall_mm = Column(Float, nullable=False)
    temperature_c = Column(Float, nullable=False)
    humidity = Column(Float, nullable=False)

    nitrogen = Column(Float, nullable=False)
    phosphorus = Column(Float, nullable=False)
    potassium = Column(Float, nullable=False)

    ph_level = Column(Float, nullable=False)
    fertilizer_kg = Column(Float, nullable=False)
    previous_yield = Column(Float, nullable=False)

    predicted_yield = Column(Float, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, unique=True, nullable=False, index=True)

    hashed_password = Column(String, nullable=False)

    role = Column(String, default="user", nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)