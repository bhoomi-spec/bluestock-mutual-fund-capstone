"""Monte Carlo Simulation page."""

from __future__ import annotations

import streamlit as st

from src.analytics.metrics import run_monte_carlo
from src.components.charts import gauge_chart, monte_carlo_chart, monte_carlo_distribution
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render Monte Carlo simulation page."""
    store = get_data_store()
    render_hero(
        "Monte Carlo Simulation",
        "10,000-scenario NAV projection with confidence intervals and risk metrics.",
        badge="Simulation",
    )

    try:
        perf = store.merged_performance()
        nav = store.nav
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    scheme_options = perf[["amfi_code", "scheme_name"]].drop_duplicates()
    scheme_map = dict(zip(scheme_options["scheme_name"], scheme_options["amfi_code"], strict=False))

    c1, c2, c3 = st.columns(3)
    with c1:
        selected_name = st.selectbox("Select Scheme", sorted(scheme_map.keys()), key="mc_scheme")
    with c2:
        years = st.selectbox("Projection Horizon", [1, 3, 5, 7, 10], index=2, key="mc_years")
    with c3:
        num_sims = st.selectbox("Simulations", [1000, 5000, 10000], index=2, key="mc_sims")

    amfi_code = scheme_map[selected_name]
    fund_nav = nav[nav["amfi_code"] == amfi_code].sort_values("date")

    if fund_nav.empty:
        st.warning("No NAV data for selected scheme.")
        return

    simulation_days = years * 252
    result = run_monte_carlo(
        fund_nav["nav"],
        simulation_days=simulation_days,
        num_simulations=num_sims,
    )

    summary = result.summary
    prob_gain = summary.loc[summary["Metric"] == "Probability of Gain (%)", "Value"].values[0]
    expected_cagr = summary.loc[summary["Metric"] == "Expected CAGR (%)", "Value"].values[0]

    render_kpi_row([
        {"label": "Current NAV", "value": f"{result.current_nav:.2f}", "sub": "Starting point"},
        {"label": "Expected NAV", "value": f"{summary.loc[summary['Metric']=='Expected NAV','Value'].values[0]:.2f}", "sub": f"{years}-year horizon"},
        {"label": "Expected CAGR", "value": f"{expected_cagr:.2f}%", "sub": "Annualized"},
        {"label": "Prob. of Gain", "value": f"{prob_gain:.1f}%", "sub": "Scenarios above current"},
    ])

    render_section_title("Projection Analysis")
    col1, col2 = st.columns([2, 1], gap="large")

    with col1:
        fig = monte_carlo_chart(
            result.median_path, result.lower_band, result.upper_band,
            result.simulation_days,
            title=f"Monte Carlo NAV Projection ({years} Years)",
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = gauge_chart(prob_gain, "Probability of Gain (%)", max_val=100)
        st.plotly_chart(fig, use_container_width=True)
        fig = monte_carlo_distribution(result.final_values, title="Final NAV Distribution")
        st.plotly_chart(fig, use_container_width=True)

    render_section_title("Simulation Summary")
    st.dataframe(summary, use_container_width=True, hide_index=True)
    download_csv_button(summary, "Download Summary CSV", "monte_carlo_summary.csv", key="mc_csv")
