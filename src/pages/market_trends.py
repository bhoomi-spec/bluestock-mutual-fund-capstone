"""SIP & Market Trends — mirrors Power BI page 4."""

from __future__ import annotations

import streamlit as st

from src.components.charts import bar_chart, heatmap_chart, line_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render SIP and market trends page."""
    store = get_data_store()
    render_hero(
        "SIP & Market Trends",
        "Monthly SIP inflows, category-wise net flows, and market trend heatmaps.",
        badge="Market Trends",
    )

    try:
        sip = store.sip_inflows
        cat_inflows = store.category_inflows
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    categories = sorted(cat_inflows["category"].unique().tolist())
    selected_cat = st.selectbox("category", ["All"] + categories, key="sip_cat")

    filtered_cat = cat_inflows if selected_cat == "All" else cat_inflows[cat_inflows["category"] == selected_cat]

    latest_sip = sip["sip_inflow_crore"].iloc[-1]
    max_sip = sip["sip_inflow_crore"].max()
    avg_sip = sip["sip_inflow_crore"].mean()
    yoy = sip["yoy_growth_pct"].dropna().iloc[-1] if sip["yoy_growth_pct"].notna().any() else 0

    render_kpi_row([
        {"label": "Latest SIP Inflow (Cr)", "value": f"{latest_sip:,.0f}", "sub": "Most recent month"},
        {"label": "Peak SIP Inflow", "value": f"{max_sip:,.0f}", "sub": "Historical max"},
        {"label": "Average SIP Inflow", "value": f"{avg_sip:,.0f}", "sub": "Monthly average"},
        {"label": "YoY Growth", "value": f"{yoy:.1f}%" if yoy else "N/A", "sub": "Year over year"},
    ])

    render_section_title("SIP & Category Flows")
    c1, c2 = st.columns(2, gap="large")

    with c1:
        fig = line_chart(sip, x="month", y="sip_inflow_crore", title="Monthly SIP Inflow", fill=True)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        top5 = (
            cat_inflows.groupby("category")["net_inflow_crore"]
            .sum()
            .reset_index()
            .nlargest(5, "net_inflow_crore")
            .sort_values("net_inflow_crore")
        )
        fig = bar_chart(top5, x="net_inflow_crore", y="category", title="Top 5 Categories by Net Inflow", orientation="h")
        st.plotly_chart(fig, use_container_width=True)

    render_section_title("Category Inflow Heatmap")
    pivot = filtered_cat.pivot_table(
        index="category", columns="month", values="net_inflow_crore", aggfunc="sum", fill_value=0,
    )
    fig = heatmap_chart(pivot, title="Category Inflow Heatmap")
    st.plotly_chart(fig, use_container_width=True)

    download_csv_button(filtered_cat, "Download Category Inflows CSV", "category_inflows.csv", key="sip_csv")
