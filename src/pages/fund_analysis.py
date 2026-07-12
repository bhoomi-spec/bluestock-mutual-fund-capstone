"""Fund Performance Analysis — mirrors Power BI page 2."""

from __future__ import annotations

import streamlit as st

from src.components.charts import bubble_chart, multi_line_chart
from src.components.ui import download_csv_button, render_hero, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render fund performance analysis page."""
    store = get_data_store()
    render_hero(
        "Fund Performance",
        "Risk-return analysis, NAV trends, and comprehensive scheme scorecards.",
        badge="Fund Analysis",
    )

    try:
        perf = store.merged_performance()
        nav = store.nav
        options = store.filter_options()
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        fund_house = st.selectbox("fund_house", ["All"] + options["fund_house"], key="fa_fh")
    with col2:
        category = st.selectbox("category", ["All"] + options["category"], key="fa_cat")
    with col3:
        plan = st.selectbox("plan", ["All"] + options["plan"], key="fa_plan")
    with col4:
        search = st.text_input("Search schemes", placeholder="Search by name...", key="fa_search")

    filtered = perf.copy()
    if fund_house != "All":
        filtered = filtered[filtered["fund_house"] == fund_house]
    if category != "All":
        filtered = filtered[filtered["category"] == category]
    if plan != "All":
        filtered = filtered[filtered["plan"] == plan]
    if search.strip():
        filtered = store.search_schemes(search)
        if fund_house != "All":
            filtered = filtered[filtered["fund_house"] == fund_house]
        if category != "All":
            filtered = filtered[filtered["category"] == category]
        if plan != "All":
            filtered = filtered[filtered["plan"] == plan]

    render_section_title("Visual Analytics")
    c1, c2 = st.columns(2, gap="large")

    with c1:
        bubble_df = filtered.dropna(subset=["return_3yr_pct", "std_dev_ann_pct", "aum_crore"])
        if not bubble_df.empty:
            fig = bubble_chart(
                bubble_df, x="return_3yr_pct", y="std_dev_ann_pct",
                size="aum_crore", color="category",
                title="Risk vs Return Analysis", hover_name="scheme_name",
            )
            st.plotly_chart(fig, use_container_width=True)

    with c2:
        scheme_codes = filtered["amfi_code"].head(8).tolist()
        nav_subset = nav[nav["amfi_code"].isin(scheme_codes)].copy()
        if not nav_subset.empty:
            nav_subset = nav_subset.merge(
                filtered[["amfi_code", "scheme_name"]], on="amfi_code", how="left"
            )
            fig = multi_line_chart(
                nav_subset, x="date", y="nav", color="scheme_name",
                title="NAV Trend",
            )
            st.plotly_chart(fig, use_container_width=True)

    render_section_title("Performance Table")
    display_cols = [
        "scheme_name", "fund_house", "category", "return_3yr_pct",
        "sharpe_ratio", "alpha", "beta", "max_drawdown_pct", "expense_ratio_pct",
    ]
    available = [c for c in display_cols if c in filtered.columns]
    st.dataframe(
        filtered[available].sort_values("return_3yr_pct", ascending=False),
        use_container_width=True,
        hide_index=True,
        height=400,
    )

    download_csv_button(filtered[available], "Download CSV", "fund_performance.csv", key="fa_csv")
