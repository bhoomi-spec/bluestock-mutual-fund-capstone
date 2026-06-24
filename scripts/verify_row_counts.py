import pandas as pd
from pathlib import Path

raw = Path("data/raw")
processed = Path("data/processed")

files = [
    "01_fund_master",
    "02_nav_history",
    "03_aum_by_fund_house",
    "04_monthly_sip_inflows",
    "05_category_inflows",
    "06_industry_folio_count",
    "07_scheme_performance",
    "08_investor_transactions",
    "09_portfolio_holdings",
    "10_benchmark_indices"
]

for f in files:

    raw_df = pd.read_csv(raw / f"{f}.csv")
    clean_df = pd.read_csv(processed / f"{f}_clean.csv")

    print(
        f"{f}: RAW={len(raw_df)} CLEAN={len(clean_df)}"
    )