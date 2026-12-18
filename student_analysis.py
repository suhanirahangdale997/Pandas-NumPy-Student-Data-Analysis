import pandas as pd
import numpy as np
from pathlib import Path

# Student Data Analysis using Pandas and NumPy

DATA_FILE = Path("students.csv")

# 1. Load the dataset
df = pd.read_csv(DATA_FILE)

print("\\n--- First five records ---")
print(df.head())

# 2. Explore the dataset
print("\\n--- Dataset shape ---")
print(df.shape)

print("\\n--- Column information ---")
print(df.info())

print("\\n--- Missing values before cleaning ---")
print(df.isnull().sum())

# 3. Clean missing values
numeric_columns = df.select_dtypes(include=np.number).columns
df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].mean())

text_columns = df.select_dtypes(include="object").columns
for column in text_columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna("Unknown")

# 4. Calculate total and average marks
subject_columns = ["Math", "Science", "English"]
df["Total_Marks"] = df[subject_columns].sum(axis=1)
df["Average_Marks"] = df[subject_columns].mean(axis=1)

# 5. Categorize performance
df["Performance"] = np.where(
    df["Average_Marks"] >= 75, "Excellent",
    np.where(df["Average_Marks"] >= 50, "Good", "Needs Improvement")
)

# 6. Display summary statistics
print("\\n--- Summary statistics ---")
print(df[subject_columns + ["Total_Marks", "Average_Marks"]].describe())

print("\\n--- Class average marks ---")
print(round(df["Average_Marks"].mean(), 2))

print("\\n--- Performance count ---")
print(df["Performance"].value_counts())

# 7. Save cleaned data
df.to_csv("cleaned_students.csv", index=False)
print("\\nCleaned data saved as cleaned_students.csv")
