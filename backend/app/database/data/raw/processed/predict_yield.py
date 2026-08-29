import os
import pandas as pd
import joblib


# Get the folder where this file is located
current_folder = os.path.dirname(
    os.path.abspath(__file__)
)


# Load the trained model
model_file = os.path.join(
    current_folder,
    "yield_prediction_model.pkl"
)

model = joblib.load(model_file)

print("Model loaded successfully!")


# Create one sample farmer input
sample = pd.DataFrame([{
    "rainfall_mm": 700,
    "temperature_c": 27,
    "humidity": 70,
    "nitrogen": 80,
    "phosphorus": 40,
    "potassium": 60,
    "ph_level": 6.5,
    "fertilizer_kg": 150,
    "previous_yield": 4.0,
    "total_nutrients": 180,
    "np_ratio": 80 / (40 + 1),
    "kn_ratio": 60 / (80 + 1),
    "yield_improvement": 0
}])


# Make prediction
prediction = model.predict(sample)


print("\nPredicted crop yield:")
print(round(prediction[0], 2), "tons per hectare")