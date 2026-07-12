"""NAV Analytics — drill-through NAV details."""

from __future__ import annotations

import streamlit as st

from src.components.charts import histogram_chart, line_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render NAV analytics page."""
    store = get_data_store()
    render_hero(
        "NAV Analytics",
        "Deep-dive into Net Asset Value history, trends, and distribution analysis.",
        badge="NAV Details",
    )

    try:
        perf = store.merged_performance()
        nav = store.nav
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    scheme_options = perf[["amfi_code", "scheme_name"]].drop_duplicates()
    scheme_map = dict(zip(scheme_options["scheme_name"], scheme_options["amfi_code"], strict=False))

    selected_name = st.selectbox(
        "Select Scheme",
        sorted(scheme_map.keys()),
        key="nav_scheme",
    )
    amfi_code = scheme_map[selected_name]
    fund_nav = nav[nav["amfi_code"] == amfi_code].sort_values("date")

    if fund_nav.empty:
        st.warning("No NAV data available for the selected scheme.")
        return

    avg_nav = fund_nav["nav"].mean()
    current_nav = fund_nav["nav"].iloc[-1]
    min_nav = fund_nav["nav"].min()
    max_nav = fund_nav["nav"].max()
    daily_returns = fund_nav["nav"].pct_change().dropna()

    render_kpi_row([
        {"label": "Average NAV", "value": f"{avg_nav:.2f}", "sub": "Average of nav"},
        {"label": "Current NAV", "value": f"{current_nav:.2f}", "sub": fund_nav["date"].iloc[-1].strftime("%d %b %Y")},
        {"label": "Min NAV", "value": f"{min_nav:.2f}", "sub": "Historical low"},
        {"label": "Max NAV", "value": f"{max_nav:.2f}", "sub": "Historical high"},
    ])

    render_section_title("NAV History")
    c1, c2 = st.columns([2, 1], gap="large")

    with c1:
        fig = line_chart(fund_nav, x="date", y="nav", title="NAV History", fill=True)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = histogram_chart(daily_returns, title="Daily Return Distribution")
        st.plotly_chart(fig, use_container_width=True)

    render_section_title("NAV Data Table")
    table_df = fund_nav[["date", "nav"]].copy()
    table_df["date"] = table_df["date"].dt.strftime("%d %B %Y")
    st.dataframe(table_df.sort_values("date", ascending=False), use_container_width=True, hide_index=True, height=350)
    download_csv_button(fund_nav, "Download NAV CSV", f"nav_{amfi_code}.csv", key="nav_csv")
