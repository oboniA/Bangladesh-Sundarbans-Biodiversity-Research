# inspects the dataset to help understand whether the dataset is dominated by one particular monitoring project.

from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
FILE_PATH = PROJECT_DIR / "data" / "rawdata" / "GBIF_data.csv"

df = pd.read_csv(FILE_PATH, sep="\t", low_memory=False)

print("\nAVAILABLE DATASET METADATA COLUMNS")

for column in df.columns:
    if any(word in column.lower() for word in [
        "dataset", "publisher", "institution", "collection",
        "publishing", "catalog"
    ]):
        print(column)

print("\nTOP DATASET KEYS")
print(df["datasetKey"].value_counts().head(15))

print("\nSAMPLE RECORDS")
columns = [
    c for c in [
        "datasetKey", "datasetName", "publishingOrg",
        "basisOfRecord", "taxonRank", "kingdom",
        "scientificName", "species", "speciesKey"
    ] if c in df.columns
]

print(df[columns].head(10).to_string(index=False))


# three important findings:
# 1. dataset contains records from multiple biodiversity projects.
# 2. Two datasets contribute approximately 90.5% of all records.
# 3. The records include different organisms, identification levels and collection methods.
