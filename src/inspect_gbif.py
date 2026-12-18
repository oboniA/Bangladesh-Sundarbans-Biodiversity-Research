
from pathlib import Path
import pandas as pd

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "rawdata"

FILE_PATH = RAW_DIR / "GBIF_data.csv"

if not FILE_PATH.exists():
    raise FileNotFoundError(f"File not found: {FILE_PATH}")

print("=" * 60)
print("GBIF SUNDARBANS DATASET INSPECTION")
print("=" * 60)

# Read the tab-delimited GBIF file
df = pd.read_csv(
    FILE_PATH,
    sep="\t",
    low_memory=False
)

print("\n1. DATASET SIZE")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\n2. COLUMN NAMES")
for column in df.columns:
    print(column)

print("\n3. FIRST FIVE RECORDS")
print(df.head().to_string())

print("\n4. TAXONOMIC GROUPS")
if "class" in df.columns:
    print(df["class"].value_counts(dropna=False).head(20))

print("\n5. RECORD TYPES")
if "basisOfRecord" in df.columns:
    print(df["basisOfRecord"].value_counts(dropna=False))

print("\n6. MISSING VALUES")
important_columns = [
    "gbifID",
    "scientificName",
    "species",
    "class",
    "decimalLatitude",
    "decimalLongitude",
    "eventDate",
    "basisOfRecord"
]

for column in important_columns:
    if column in df.columns:
        missing = df[column].isna().sum()
        percentage = (missing / len(df)) * 100
        print(f"{column}: {missing:,} ({percentage:.2f}%)")
    else:
        print(f"{column}: Column not available")

print("\n7. DISTINCT TAXONOMIC NAMES")
if "scientificName" in df.columns:
    print(df["scientificName"].nunique())

print("\n8. DUPLICATE GBIF IDS")
if "gbifID" in df.columns:
    print(df["gbifID"].duplicated().sum())

print("\nInspection completed.")
