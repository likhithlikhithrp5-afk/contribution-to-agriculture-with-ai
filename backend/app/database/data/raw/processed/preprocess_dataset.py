import pandas as pd
import os

# Location of the current folder
current_folder = os.path.dirname(os.path.abspath(__file__))

# Our generated CSV is in the parent "processed" folder
input_file = os.path.join(
    current_folder,
    "..",
    "..",
    "processed",
    "agricultural_data.csv"
)

# Read the dataset
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Reset index
df = df.reset_index(drop=True)

print("Cleaned dataset shape:", df.shape)

# Save cleaned dataset in the same folder as this script
output_file = os.path.join(
    current_folder,
    "cleaned_agricultural_data.csv"
)

df.to_csv(output_file, index=False)

print("Dataset cleaned successfully!")
print("Saved to:", output_file)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())