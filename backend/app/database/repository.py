from sqlalchemy.orm import Session

from backend.app.database.models import Prediction


def create_prediction(
    db: Session,
    rainfall_mm: float,
    temperature_c: float,
    humidity: float,
    nitrogen: float,
    phosphorus: float,
    potassium: float,
    ph_level: float,
    fertilizer_kg: float,
    previous_yield: float,
    predicted_yield: float
):
    prediction = Prediction(
        rainfall_mm=rainfall_mm,
        temperature_c=temperature_c,
        humidity=humidity,
        nitrogen=nitrogen,
        phosphorus=phosphorus,
        potassium=potassium,
        ph_level=ph_level,
        fertilizer_kg=fertilizer_kg,
        previous_yield=previous_yield,
        predicted_yield=predicted_yield
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    return prediction

def get_predictions(db: Session):
    return db.query(Prediction).order_by(Prediction.id.desc()).all()