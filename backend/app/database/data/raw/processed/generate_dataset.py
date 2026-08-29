import os
import random
import pandas as pd

random.seed(42)

NUM_RECORDS = 500

crops = [
    "Wheat",
    "Rice",
    "Maize",
    "Cotton",
    "Sugarcane"
]

data = []

for _ in range(NUM_RECORDS):

    crop = random.choice(crops)

    rainfall = round(random.uniform(300, 1200), 2)
    temperature = round(random.uniform(18, 35), 2)
    humidity = round(random.uniform(40, 90), 2)

    nitrogen = round(random.uniform(20, 120), 2)
    phosphorus = round(random.uniform(10, 80), 2)
    potassium = round(random.uniform(10, 100), 2)

    ph_level = round(random.uniform(5.5, 8.0), 2)

    fertilizer = round(random.uniform(50, 300), 2)

    previous_yield = round(random.uniform(1.5, 6.0), 2)

    yield_value = (
        previous_yield
        + (rainfall / 1000)
        + (nitrogen / 150)
        + (phosphorus / 150)
        + (potassium / 200)
        + (humidity / 300)
        - abs(ph_level - 6.5) / 5
        + random.uniform(-0.3, 0.3)
    )

    yield_value = round(max(yield_value, 0.5), 2)

    data.append({
        "crop": crop,
        "rainfall_mm": rainfall,
        "temperature_c": temperature,
        "humidity": humidity,
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "ph_level": ph_level,
        "fertilizer_kg": fertilizer,
        "previous_yield": previous_yield,
        "yield_tons_per_hectare": yield_value
    })


df = pd.DataFrame(data)


# Find project root
project_root = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "..",
        ".."
    )
)


# Save inside data/processed
output_folder = os.path.join(
    project_root,
    "data",
    "processed"
)

os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(
    output_folder,
    "agricultural_data.csv"
)

df.to_csv(output_file, index=False)

print("Dataset created successfully!")
print("File:", output_file)
print("Rows:", len(df))
print("Columns:", len(df.columns))
print()
print("Column names:")
print(df.columns.tolist())