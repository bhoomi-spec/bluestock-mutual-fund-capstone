import pandas as pd
from pathlib import Path

raw = Path("data/raw")
processed = Path("data/processed")

processed.mkdir(exist_ok=True)

files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for file in files:

    df = pd.read_csv(raw / file)

    df = df.drop_duplicates()

    output_name = (
        file.replace(".csv", "_clean.csv")
    )

    df.to_csv(
        processed / output_name,
        index=False
    )

    print(
        f"Processed: {file}"
    )

print("\nAll datasets processed.")