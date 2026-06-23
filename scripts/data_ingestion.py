import pandas as pd
from pathlib import Path

raw_path = Path("data/raw")

for file in raw_path.glob("*.csv"):

    print("\n" + "="*70)

    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("\nSHAPE")
    print(df.shape)

    print("\nDTYPES")
    print(df.dtypes)

    print("\nHEAD")
    print(df.head())

print("\nAll files loaded successfully.")