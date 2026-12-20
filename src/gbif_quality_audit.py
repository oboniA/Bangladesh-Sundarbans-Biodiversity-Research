# RUN: python src/gbif_quality_audit.py

# Exploratory data-quality assessment
# examined overall data quality
# 1. Record types
# 2. Taxonomic ranks
# 3. Species-level identification
# 4. Dataset contributions
# 5. Record type by taxonomic rank
# 6. Taxonomic group distribution
# 7. Spatial and temporal coverage


from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "rawdata"

OUTPUT_DIR = PROJECT_DIR / "outputs" / "tables"

FILE_PATH = RAW_DIR / "GBIF_data.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Loading GBIF dataset...")

df = pd.read_csv(
    FILE_PATH,
    sep="\t",
    low_memory=False
)

print(f"Loaded {len(df):,} records")

# --------------------------------------------------
# 1. Record types
# --------------------------------------------------

print("\n1. RECORD TYPES")

record_types = (
    df["basisOfRecord"]
    .value_counts(dropna=False)
    .rename_axis("basisOfRecord")
    .reset_index(name="records")
)

record_types["percentage"] = (
    record_types["records"] / len(df) * 100
)

print(record_types.to_string(index=False))

record_types.to_csv(
    OUTPUT_DIR / "record_types.csv",
    index=False
)

# --------------------------------------------------
# 2. Taxonomic ranks
# --------------------------------------------------

print("\n2. TAXONOMIC RANKS")

taxonomic_ranks = (
    df["taxonRank"]
    .value_counts(dropna=False)
    .rename_axis("taxonRank")
    .reset_index(name="records")
)

taxonomic_ranks["percentage"] = (
    taxonomic_ranks["records"] / len(df) * 100
)

print(taxonomic_ranks.to_string(index=False))

taxonomic_ranks.to_csv(
    OUTPUT_DIR / "taxonomic_ranks.csv",
    index=False
)

# --------------------------------------------------
# 3. Species-level identification
# --------------------------------------------------

print("\n3. SPECIES IDENTIFICATION")

species_identified = df["species"].notna().sum()
species_missing = df["species"].isna().sum()

print("Species identified:", species_identified)
print("Species missing:", species_missing)

if "speciesKey" in df.columns:
    print(
        "Distinct GBIF species keys:",
        df["speciesKey"].nunique()
    )

# --------------------------------------------------
# 4. Dataset contributions
# --------------------------------------------------

print("\n4. TOP CONTRIBUTING DATASETS")

dataset_summary = (
    df.groupby("datasetKey", dropna=False)
    .agg(
        records=("gbifID", "count"),
        record_types=("basisOfRecord", "nunique"),
        species_identified=("species", "count")
    )
    .reset_index()
    .sort_values("records", ascending=False)
)

dataset_summary["percentage"] = (
    dataset_summary["records"] / len(df) * 100
)

print(dataset_summary.head(15).to_string(index=False))

dataset_summary.to_csv(
    OUTPUT_DIR / "dataset_contributions.csv",
    index=False
)

# --------------------------------------------------
# 5. Record type by taxonomic rank
# --------------------------------------------------

print("\n5. RECORD TYPE BY TAXONOMIC RANK")

record_rank = pd.crosstab(
    df["basisOfRecord"],
    df["taxonRank"],
    margins=True
)

print(record_rank)

record_rank.to_csv(
    OUTPUT_DIR / "record_type_by_taxonomic_rank.csv"
)

# --------------------------------------------------
# 6. Taxonomic group distribution
# --------------------------------------------------

print("\n6. KINGDOM DISTRIBUTION")

kingdom_summary = (
    df["kingdom"]
    .value_counts(dropna=False)
    .rename_axis("kingdom")
    .reset_index(name="records")
)

print(kingdom_summary.to_string(index=False))

kingdom_summary.to_csv(
    OUTPUT_DIR / "kingdom_distribution.csv",
    index=False
)

# --------------------------------------------------
# 7. Spatial and temporal coverage
# --------------------------------------------------

print("\n7. TEMPORAL COVERAGE")

print("Earliest year:", df["year"].min())
print("Latest year:", df["year"].max())

print("\n8. COORDINATE RANGE")

print("Latitude:")
print(df["decimalLatitude"].describe())

print("\nLongitude:")
print(df["decimalLongitude"].describe())

print("\nAudit completed successfully.")

print("Reports saved in:", OUTPUT_DIR)
