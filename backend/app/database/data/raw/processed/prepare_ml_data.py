import os
import pandas as pd
from sklearn.model_selection import train_test_split


# Get current folder
current_folder = os.path.dirname(
    os.path.abspath(__file__)
)


# Load feature-engineered dataset
input_file = os.path.join(
    current_folder,
    "feature_engineered_data.csv"
)

df = pd.read_csv(input_file)

print("Dataset loaded successfully!")
print("Shape:", df.shape)


# Input features (X)
features = [
    "rainfall_mm",
    "temperature_c",
    "humidity",
    "nitrogen",
    "phosphorus",
    "potassium",
    "ph_level",
    "fertilizer_kg",
    "previous_yield",
    "total_nutrients",
    "np_ratio",
    "kn_ratio",
    "yield_improvement"
]


# Target (y)
target = "yield_tons_per_hectare"


X = df[features]
y = df[target]


print("\nX shape:", X.shape)
print("y shape:", y.shape)


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


print("\nTraining data:")
print("X_train:", X_train.shape)
print("y_train:", y_train.shape)

print("\nTesting data:")
print("X_test:", X_test.shape)
print("y_test:", y_test.shape)


# Save the prepared datasets
X_train.to_csv(
    os.path.join(current_folder, "X_train.csv"),
    index=False
)

X_test.to_csv(
    os.path.join(current_folder, "X_test.csv"),
    index=False
)

y_train.to_csv(
    os.path.join(current_folder, "y_train.csv"),
    index=False
)

y_test.to_csv(
    os.path.join(current_folder, "y_test.csv"),
    index=False
)


print("\nML data preparation completed successfully!")
