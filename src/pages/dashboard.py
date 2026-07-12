"""Industry Overview Dashboard — mirrors Power BI page 1."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.analytics.metrics import format_compact
from src.components.charts import horizontal_bar, line_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render the main industry overview dashboard."""
    store = get_data_store()
    render_hero(
        "Industry Overview",
        "Real-time mutual fund industry intelligence — AUM, SIP inflows, folios & scheme coverage.",
        badge="Dashboard",
    )

    try:
        aum_df = store.aum.copy()
        sip_df = store.sip_inflows.copy()
        folio_df = store.folio_count.copy()
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    latest_aum = aum_df[aum_df["date"] == aum_df["date"].max()]
    total_aum = latest_aum["aum_lakh_crore"].sum()
    max_sip = sip_df["sip_inflow_crore"].max()
    max_folios = folio_df["total_folios_crore"].max()
    total_schemes = int(latest_aum["num_schemes"].sum())

    render_kpi_row([
        {"label": "Total AUM (₹ Lakh Cr)", "value": f"{total_aum:.2f}", "sub": "Sum of aum_lakh_crore"},
        {"label": "SIP Inflows (₹ Cr)", "value": format_compact(max_sip), "sub": "Max of sip_inflow_crore"},
        {"label": "Total Folios (Cr)", "value": f"{max_folios:.2f}", "sub": "Max of total_folios_crore"},
        {"label": "Schemes KPI", "value": format_compact(total_schemes, ""), "sub": "Sum of num_schemes"},
    ])

    render_section_title("Industry Trends")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        aum_trend = (
            aum_df.groupby(aum_df["date"].dt.year)["aum_lakh_crore"]
            .sum()
            .reset_index()
        )
        aum_trend.columns = ["year", "aum_lakh_crore"]
        fig = line_chart(
            aum_trend, x="year", y="aum_lakh_crore",
            title="Industry AUM Trend (2022–2025)", fill=True,
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fund_aum = (
            latest_aum.groupby("fund_house")["aum_lakh_crore"]
            .sum()
            .reset_index()
        )
        fig = horizontal_bar(fund_aum, y="fund_house", x="aum_lakh_crore", title="AUM by Fund House", top_n=10)
        st.plotly_chart(fig, use_container_width=True)

    with st.expander("Export Data"):
        col_a, col_b = st.columns(2)
        with col_a:
            download_csv_button(aum_trend, "Download AUM Trend CSV", "aum_trend.csv", key="dash_aum")
        with col_b:
            download_csv_button(fund_aum, "Download Fund House AUM CSV", "fund_house_aum.csv", key="dash_fh")
