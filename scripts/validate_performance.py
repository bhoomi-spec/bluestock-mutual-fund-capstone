import pandas as pd

perf = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

print("\nExpense Ratio < 0.1%")
print(
    (perf["expense_ratio_pct"] < 0.1).sum()
)

print("\nExpense Ratio > 2.5%")
print(
    (perf["expense_ratio_pct"] > 2.5).sum()
)

print("\nNegative AUM")
print(
    (perf["aum_crore"] <= 0).sum()
)

print("\nInvalid Ratings")
print(
    ((perf["morningstar_rating"] < 1) |
     (perf["morningstar_rating"] > 5)).sum()
)

print("\nExtreme 1Y Returns (>100%)")
print(
    (perf["return_1yr_pct"] > 100).sum()
)

print("\nExtreme Negative Returns (< -50%)")
print(
    (perf["return_1yr_pct"] < -50).sum()
)