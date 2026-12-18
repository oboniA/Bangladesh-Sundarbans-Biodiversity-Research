
import sys
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

# Locate the project directory
project_dir = Path(__file__).resolve().parents[1]

print("PROJECT ENVIRONMENT CHECK")
print("-------------------------")

print("Python version:", sys.version)
print("Python executable:", sys.executable)
print("Project directory:", project_dir)

print("\nLibrary versions:")
print("Pandas:", pd.__version__)
print("NumPy:", np.__version__)
print("Matplotlib:", matplotlib.__version__)

# Create a small test dataset
data = {
    "species": ["Sundarbans deer", "Fishing cat", "Saltwater crocodile"],
    "observations": [25, 8, 12]
}

df = pd.DataFrame(data)

print("\nSample biodiversity dataset:")
print(df)

# Save a test CSV file
output_dir = project_dir / "outputs" / "tables"
output_dir.mkdir(parents=True, exist_ok=True)

df.to_csv(output_dir / "test_biodiversity.csv", index=False)

print("\nTest CSV saved successfully.")
