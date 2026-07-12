"""Benchmark Analysis page."""

from __future__ import annotations

import streamlit as st

from src.components.charts import line_chart, multi_line_chart, radar_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render benchmark comparison page."""
    store = get_data_store()
    render_hero(
        "Benchmark Analysis",
        "Compare fund performance against NIFTY50, NIFTY100, and other benchmark indices.",
        badge="Benchmarks",
    )

    try:
        benchmark = store.benchmark
        perf = store.merged_performance()
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    indices = sorted(benchmark["index_name"].unique().tolist())
    selected_indices = st.multiselect(
        "Select Benchmark Indices",
        indices,
        default=indices[:3] if len(indices) >= 3 else indices,
        key="bench_idx",
    )

    if not selected_indices:
        st.info("Select at least one benchmark index.")
        return

    bench_filtered = benchmark[benchmark["index_name"].isin(selected_indices)].copy()
    bench_filtered = bench_filtered.sort_values("date")

    latest = bench_filtered.groupby("index_name").last().reset_index()
    render_kpi_row([
        {
            "label": row["index_name"],
            "value": f"{row['close_value']:,.0f}",
            "sub": row["date"].strftime("%d %b %Y"),
        }
        for _, row in latest.iterrows()
    ][:4])

    render_section_title("Index Performance Trend")
    fig = multi_line_chart(
        bench_filtered, x="date", y="close_value", color="index_name",
        title="Benchmark Index Trends",
    )
    st.plotly_chart(fig, use_container_width=True)

    render_section_title("Fund vs Benchmark")
    c1, c2 = st.columns(2)
    with c1:
        fund_house = st.selectbox("Fund House", ["All"] + sorted(perf["fund_house"].unique().tolist()), key="bench_fh")
    with c2:
        category = st.selectbox("Category", ["All"] + sorted(perf["category"].unique().tolist()), key="bench_cat")

    filtered = perf.copy()
    if fund_house != "All":
        filtered = filtered[filtered["fund_house"] == fund_house]
    if category != "All":
        filtered = filtered[filtered["category"] == category]

    if "benchmark_3yr_pct" in filtered.columns:
        compare_df = filtered.dropna(subset=["return_3yr_pct", "benchmark_3yr_pct"]).head(10)
        if not compare_df.empty:
            fig = line_chart(
                compare_df.melt(id_vars=["scheme_name"], value_vars=["return_3yr_pct", "benchmark_3yr_pct"],
                                var_name="Metric", value_name="Return %"),
                x="scheme_name", y="Return %", color="Metric",
                title="Fund Return vs Benchmark (3Y)",
            )
            st.plotly_chart(fig, use_container_width=True)

            radar_data = compare_df.head(1).iloc[0]
            categories = ["Return 3Y", "Alpha", "Sharpe", "Sortino"]
            values = [
                min(radar_data.get("return_3yr_pct", 0) / 50 * 100, 100),
                min(abs(radar_data.get("alpha", 0)) * 100, 100),
                min(radar_data.get("sharpe_ratio", 0) * 50, 100),
                min(radar_data.get("sortino_ratio", 0) * 50, 100),
            ]
            fig = radar_chart(categories, values, title=f"Risk Profile — {radar_data['scheme_name'][:40]}")
            st.plotly_chart(fig, use_container_width=True)

    display_cols = [c for c in ["scheme_name", "return_3yr_pct", "benchmark_3yr_pct", "alpha", "beta", "sharpe_ratio"] if c in filtered.columns]
    st.dataframe(filtered[display_cols].sort_values("return_3yr_pct", ascending=False), use_container_width=True, hide_index=True)
    download_csv_button(filtered[display_cols], "Download Benchmark CSV", "benchmark_analysis.csv", key="bench_csv")
