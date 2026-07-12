from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]

DATA = ROOT / "data" / "processed"


@st.cache_data(show_spinner=False)
def load_data():

    files = {
        "fund_master": "01_fund_master_clean.csv",
        "nav": "02_nav_history_clean.csv",
        "aum": "03_aum_by_fund_house_clean.csv",
        "sip": "04_monthly_sip_inflows_clean.csv",
        "category": "05_category_inflows_clean.csv",
        "folio": "06_industry_folio_count_clean.csv",
        "performance": "07_scheme_performance_clean.csv",
        "transactions": "08_investor_transactions_clean.csv",
        "holdings": "09_portfolio_holdings_clean.csv",
        "benchmark": "10_benchmark_indices_clean.csv",
    }

    datasets = {}

    missing = []

    for name, file in files.items():

        path = DATA / file

        if path.exists():

            datasets[name] = pd.read_csv(path)

        else:

            missing.append(file)

    if missing:

        raise FileNotFoundError(

            "Missing dataset(s):\n\n"

            + "\n".join(missing)

        )

    if "nav" in datasets:

        datasets["nav"]["date"] = pd.to_datetime(

            datasets["nav"]["date"]

        )

    if "transactions" in datasets:

        datasets["transactions"]["transaction_date"] = pd.to_datetime(

            datasets["transactions"]["transaction_date"]

        )

    if "benchmark" in datasets:

        datasets["benchmark"]["date"] = pd.to_datetime(

            datasets["benchmark"]["date"]

        )

    return datasets


@st.cache_data(show_spinner=False)
def dataset_summary(data):

    summary = []

    for name, df in data.items():

        summary.append({

            "Dataset": name,

            "Rows": len(df),

            "Columns": len(df.columns),

            "Missing Values": int(df.isna().sum().sum())

        })

    return pd.DataFrame(summary)


def get_dataset(data, name):

    return data.get(name).copy()


def refresh_cache():

    st.cache_data.clear()