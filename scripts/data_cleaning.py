import pandas as pd
from pathlib import Path

raw = Path("data/raw")
processed = Path("data/processed")

processed.mkdir(exist_ok=True)

# -------------------------
# NAV HISTORY
# -------------------------

nav = pd.read_csv(raw / "02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.drop_duplicates()

nav = nav.sort_values(
    ["amfi_code", "date"]
)

nav.to_csv(
    processed / "clean_nav.csv",
    index=False
)

print("NAV cleaned:", nav.shape)

# -------------------------
# TRANSACTIONS
# -------------------------

tx = pd.read_csv(
    raw / "08_investor_transactions.csv"
)

tx["transaction_date"] = pd.to_datetime(
    tx["transaction_date"]
)

tx = tx.drop_duplicates()

tx.to_csv(
    processed / "clean_transactions.csv",
    index=False
)

print("Transactions cleaned:", tx.shape)

print("\nCleaning Complete")