import pandas as pd

perf = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

print("\nColumns:")
print(perf.columns.tolist())

print("\nShape:")
print(perf.shape)

print("\nData Types:")
print(perf.dtypes)

print("\nMissing Values:")
print(perf.isna().sum())