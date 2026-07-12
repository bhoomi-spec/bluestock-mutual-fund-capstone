"""Cached data access layer for all Bluestock datasets."""

from __future__ import annotations

from functools import lru_cache
from typing import Any

import pandas as pd
import streamlit as st

from src.config import DATASET_MAP, REPORT_FILES, ROOT_DIR
from src.data.validator import ValidationResult, format_validation_errors, validate_file

DATE_COLUMNS: dict[str, list[str]] = {
    "fund_master": ["launch_date"],
    "nav_history": ["date"],
    "nav_clean": ["date"],
    "aum": ["date"],
    "sip_inflows": ["month"],
    "category_inflows": ["month"],
    "folio_count": ["month"],
    "holdings": ["portfolio_date"],
    "benchmark": ["date"],
    "transactions": ["transaction_date"],
}

REQUIRED_COLUMNS: dict[str, list[str]] = {
    "fund_master": ["amfi_code", "fund_house", "scheme_name", "category"],
    "nav_history": ["amfi_code", "date", "nav"],
    "nav_clean": ["amfi_code", "date", "nav"],
    "aum": ["date", "fund_house", "aum_lakh_crore"],
    "sip_inflows": ["month", "sip_inflow_crore"],
    "category_inflows": ["month", "category", "net_inflow_crore"],
    "folio_count": ["month", "total_folios_crore"],
    "performance": ["amfi_code", "scheme_name", "return_3yr_pct", "sharpe_ratio"],
    "transactions": ["transaction_date", "transaction_type", "amount_inr", "state"],
    "holdings": ["amfi_code", "stock_name", "sector", "weight_pct"],
    "benchmark": ["date", "index_name", "close_value"],
}


def _parse_dates(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Parse known date columns without mutating unrelated fields."""
    out = df.copy()
    for col in columns:
        if col in out.columns:
            out[col] = pd.to_datetime(out[col], errors="coerce")
    return out


@st.cache_data(show_spinner=False)
def load_csv(path_key: str) -> pd.DataFrame:
    """Load and cache a primary dataset by logical key."""
    path = DATASET_MAP[path_key]
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    df = pd.read_csv(path)
    date_cols = DATE_COLUMNS.get(path_key, [])
    return _parse_dates(df, date_cols)


@st.cache_data(show_spinner=False)
def load_report(report_key: str) -> pd.DataFrame:
    """Load pre-computed report CSV if available."""
    path = REPORT_FILES[report_key]
    if not path.exists():
        raise FileNotFoundError(f"Report not found: {path}")
    return pd.read_csv(path)


@st.cache_data(show_spinner=False)
def get_nav_data() -> pd.DataFrame:
    """Return NAV history, preferring clean_nav when available."""
    if DATASET_MAP["nav_clean"].exists():
        return load_csv("nav_clean")
    return load_csv("nav_history")


class DataStore:
    """Central accessor for datasets with validation helpers."""

    def __init__(self) -> None:
        self.root = ROOT_DIR

    def validate_all(self) -> list[ValidationResult]:
        """Validate all primary datasets."""
        results: list[ValidationResult] = []
        for key, path in DATASET_MAP.items():
            required = REQUIRED_COLUMNS.get(key)
            results.append(validate_file(path, required))
        return results

    def validation_message(self) -> str:
        """Return formatted validation message if any dataset is invalid."""
        return format_validation_errors(self.validate_all())

    @property
    def fund_master(self) -> pd.DataFrame:
        return load_csv("fund_master")

    @property
    def nav(self) -> pd.DataFrame:
        return get_nav_data()

    @property
    def aum(self) -> pd.DataFrame:
        return load_csv("aum")

    @property
    def sip_inflows(self) -> pd.DataFrame:
        return load_csv("sip_inflows")

    @property
    def category_inflows(self) -> pd.DataFrame:
        return load_csv("category_inflows")

    @property
    def folio_count(self) -> pd.DataFrame:
        return load_csv("folio_count")

    @property
    def performance(self) -> pd.DataFrame:
        return load_csv("performance")

    @property
    def transactions(self) -> pd.DataFrame:
        return load_csv("transactions")

    @property
    def holdings(self) -> pd.DataFrame:
        return load_csv("holdings")

    @property
    def benchmark(self) -> pd.DataFrame:
        return load_csv("benchmark")

    def merged_performance(self) -> pd.DataFrame:
        """Join performance with fund master metadata."""
        perf = self.performance.copy()
        master = self.fund_master[["amfi_code", "category", "sub_category", "plan", "risk_category"]]
        return perf.merge(master, on="amfi_code", how="left", suffixes=("", "_master"))

    def search_schemes(self, query: str) -> pd.DataFrame:
        """Search schemes by name or fund house."""
        df = self.merged_performance()
        if not query.strip():
            return df
        mask = (
            df["scheme_name"].str.contains(query, case=False, na=False)
            | df["fund_house"].str.contains(query, case=False, na=False)
            | df["category"].str.contains(query, case=False, na=False)
        )
        return df[mask]

    def filter_options(self) -> dict[str, list[Any]]:
        """Distinct filter values for UI controls."""
        perf = self.merged_performance()
        return {
            "fund_house": sorted(perf["fund_house"].dropna().unique().tolist()),
            "category": sorted(perf["category"].dropna().unique().tolist()),
            "plan": sorted(perf["plan"].dropna().unique().tolist()),
        }

    def transaction_filter_options(self) -> dict[str, list[Any]]:
        """Distinct investor analytics filter values."""
        tx = self.transactions
        return {
            "state": sorted(tx["state"].dropna().unique().tolist()),
            "age_group": sorted(tx["age_group"].dropna().unique().tolist()),
            "city_tier": sorted(tx["city_tier"].dropna().unique().tolist()),
        }


@lru_cache(maxsize=1)
def get_data_store() -> DataStore:
    """Singleton data store accessor."""
    return DataStore()
