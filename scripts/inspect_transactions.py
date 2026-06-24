import pandas as pd

tx = pd.read_csv(
    "data/raw/08_investor_transactions.csv"
)

print("\nRows:")
print(len(tx))

print("\nTransaction Types:")
print(tx["transaction_type"].unique())

print("\nKYC Status:")
print(tx["kyc_status"].unique())

print("\nAmount <= 0:")
print((tx["amount_inr"] <= 0).sum())

print("\nDuplicate Rows:")
print(tx.duplicated().sum())

print("\nMissing Values:")
print(tx.isna().sum())