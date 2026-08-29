import os
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib


# Get the current folder
current_folder = os.path.dirname(
    os.path.abspath(__file__)
)


# Load training data
X_train = pd.read_csv(
    os.path.join(current_folder, "X_train.csv")
)

y_train = pd.read_csv(
    os.path.join(current_folder, "y_train.csv")
).squeeze()


# Load testing data
X_test = pd.read_csv(
    os.path.join(current_folder, "X_test.csv")
)

y_test = pd.read_csv(
    os.path.join(current_folder, "y_test.csv")
).squeeze()


print("Training data loaded!")
print("X_train:", X_train.shape)
print("y_train:", y_train.shape)

print("X_test:", X_test.shape)
print("y_test:", y_test.shape)


# Create Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)


# Train the model
print("\nTraining Random Forest model...")

model.fit(
    X_train,
    y_train
)

print("Model training completed!")


# Make predictions
y_pred = model.predict(X_test)


# Evaluate model
mae = mean_absolute_error(
    y_test,
    y_pred
)

mse = mean_squared_error(
    y_test,
    y_pred
)

rmse = mse ** 0.5

r2 = r2_score(
    y_test,
    y_pred
)


print("\nModel Evaluation")
print("----------------")
print("MAE :", round(mae, 4))
print("MSE :", round(mse, 4))
print("RMSE:", round(rmse, 4))
print("R2  :", round(r2, 4))


# Save trained model
model_file = os.path.join(
    current_folder,
    "yield_prediction_model.pkl"
)

joblib.dump(
    model,
    model_file
)


print("\nModel saved successfully!")
print("Model file:", model_file)