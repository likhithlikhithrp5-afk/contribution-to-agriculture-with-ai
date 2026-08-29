import os
import pandas as pd


# Get the folder where this file is located
current_folder = os.path.dirname(
    os.path.abspath(__file__)
)

# Input cleaned dataset
input_file = os.path.join(
    current_folder,
    "cleaned_agricultural_data.csv"
)

# Read the cleaned dataset
df = pd.read_csv(input_file)

print("Original columns:")
print(df.columns.tolist())


# -----------------------------
# FEATURE ENGINEERING
# -----------------------------

# 1. Total soil nutrients
df["total_nutrients"] = (
    df["nitrogen"]
    + df["phosphorus"]
    + df["potassium"]
)


# 2. Nitrogen to phosphorus ratio
df["np_ratio"] = (
    df["nitrogen"]
    / (df["phosphorus"] + 1)
)


# 3. Potassium to nitrogen ratio
df["kn_ratio"] = (
    df["potassium"]
    / (df["nitrogen"] + 1)
)


# 4. Rainfall category
df["rainfall_category"] = pd.cut(
    df["rainfall_mm"],
    bins=[0, 500, 800, float("inf")],
    labels=[
        "Low",
        "Medium",
        "High"
    ]
)


# 5. Temperature category
df["temperature_category"] = pd.cut(
    df["temperature_c"],
    bins=[0, 20, 30, float("inf")],
    labels=[
        "Low",
        "Moderate",
        "High"
    ]
)


# 6. Soil pH category
df["ph_category"] = pd.cut(
    df["ph_level"],
    bins=[0, 5.5, 7.5, 14],
    labels=[
        "Acidic",
        "Optimal",
        "Alkaline"
    ]
)


# 7. Yield improvement compared
# with previous yield
df["yield_improvement"] = (
    df["yield_tons_per_hectare"]
    - df["previous_yield"]
)


# Save feature-engineered dataset
output_file = os.path.join(
    current_folder,
    "feature_engineered_data.csv"
)

df.to_csv(
    output_file,
    index=False
)


print("\nFeature engineering completed!")

print("\nNew columns:")
print([
    "total_nutrients",
    "np_ratio",
    "kn_ratio",
    "rainfall_category",
    "temperature_category",
    "ph_category",
    "yield_improvement"
])

print("\nFinal dataset shape:")
print(df.shape)

print("\nSaved to:")
print(output_file)