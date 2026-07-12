"""Investor Analytics — mirrors Power BI page 3."""

from __future__ import annotations

import streamlit as st

from src.components.charts import bar_chart, donut_chart, line_chart
from src.components.ui import download_csv_button, render_hero, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render investor analytics page."""
    store = get_data_store()
    render_hero(
        "Investor Analytics",
        "Transaction patterns, demographic insights, and investor behavior analysis.",
        badge="Investors",
    )

    try:
        tx = store.transactions
        options = store.transaction_filter_options()
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    c1, c2, c3 = st.columns(3)
    with c1:
        state = st.selectbox("state", ["All"] + options["state"], key="inv_state")
    with c2:
        age_group = st.selectbox("age_group", ["All"] + options["age_group"], key="inv_age")
    with c3:
        city_tier = st.selectbox("city_tier", ["All"] + options["city_tier"], key="inv_tier")

    filtered = tx.copy()
    if state != "All":
        filtered = filtered[filtered["state"] == state]
    if age_group != "All":
        filtered = filtered[filtered["age_group"] == age_group]
    if city_tier != "All":
        filtered = filtered[filtered["city_tier"] == city_tier]

    render_section_title("Investor Insights")
    r1c1, r1c2 = st.columns(2, gap="large")
    r2c1, r2c2 = st.columns(2, gap="large")

    with r1c1:
        by_state = (
            filtered.groupby("state")["amount_inr"]
            .sum()
            .reset_index()
            .sort_values("amount_inr", ascending=True)
            .tail(10)
        )
        fig = bar_chart(by_state, x="amount_inr", y="state", title="Transaction Amount by State", orientation="h")
        st.plotly_chart(fig, use_container_width=True)

    with r1c2:
        by_type = filtered.groupby("transaction_type")["amount_inr"].sum().reset_index()
        fig = donut_chart(by_type, names="transaction_type", values="amount_inr", title="Transaction Type Split")
        st.plotly_chart(fig, use_container_width=True)

    with r2c1:
        sip_only = filtered[filtered["transaction_type"] == "SIP"]
        if not sip_only.empty:
            by_age = sip_only.groupby("age_group")["amount_inr"].mean().reset_index()
            by_age.columns = ["age_group", "avg_amount_inr"]
            fig = bar_chart(by_age, x="age_group", y="avg_amount_inr", title="Average SIP Amount by Age Group")
            st.plotly_chart(fig, use_container_width=True)

    with r2c2:
        monthly = (
            filtered.groupby(filtered["transaction_date"].dt.to_period("M").astype(str))["amount_inr"]
            .sum()
            .reset_index()
        )
        monthly.columns = ["month", "amount_inr"]
        fig = line_chart(monthly, x="month", y="amount_inr", title="Monthly Transaction Volume", fill=True)
        st.plotly_chart(fig, use_container_width=True)

    st.dataframe(filtered.head(500), use_container_width=True, hide_index=True, height=300)
    download_csv_button(filtered, "Download Transactions CSV", "investor_transactions.csv", key="inv_csv")
