"""Portfolio Optimizer — Markowitz Efficient Frontier."""

from __future__ import annotations

import streamlit as st

from src.analytics.metrics import run_markowitz
from src.components.charts import donut_chart, efficient_frontier, heatmap_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render portfolio optimization page."""
    store = get_data_store()
    render_hero(
        "Portfolio Optimizer",
        "Markowitz efficient frontier — maximum Sharpe and minimum variance allocations.",
        badge="Markowitz",
    )

    try:
        nav = store.nav
        perf = store.merged_performance()
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    scheme_options = perf[["amfi_code", "scheme_name"]].drop_duplicates()
    default_codes = nav["amfi_code"].unique()[:5].tolist()

    selected = st.multiselect(
        "Select funds for optimization (3–10 recommended)",
        options=scheme_options["amfi_code"].tolist(),
        default=default_codes,
        format_func=lambda x: scheme_options.set_index("amfi_code").loc[x, "scheme_name"],
        key="port_funds",
    )

    num_portfolios = st.slider("Number of simulated portfolios", 1000, 20000, 10000, step=1000, key="port_n")

    if len(selected) < 2:
        st.info("Select at least 2 funds to run portfolio optimization.")
        return

    nav_pivot = nav[nav["amfi_code"].isin(selected)].pivot(index="date", columns="amfi_code", values="nav")
    returns = nav_pivot.pct_change().dropna()

    if returns.empty or len(returns.columns) < 2:
        st.warning("Insufficient overlapping NAV data for selected funds.")
        return

    valid_codes = returns.columns.tolist()
    result = run_markowitz(returns, valid_codes, num_portfolios=num_portfolios)

    render_kpi_row([
        {"label": "Max Sharpe Return", "value": f"{result.max_sharpe_metrics['Return']*100:.2f}%", "sub": "Annualized"},
        {"label": "Max Sharpe Risk", "value": f"{result.max_sharpe_metrics['Risk']*100:.2f}%", "sub": "Std Dev"},
        {"label": "Max Sharpe Ratio", "value": f"{result.max_sharpe_metrics['Sharpe']:.3f}", "sub": "Optimal portfolio"},
        {"label": "Min Variance Risk", "value": f"{result.min_variance_metrics['Risk']*100:.2f}%", "sub": "Lowest risk"},
    ])

    render_section_title("Efficient Frontier")
    fig = efficient_frontier(result.frontier, result.max_sharpe_metrics, result.min_variance_metrics)
    st.plotly_chart(fig, use_container_width=True)

    c1, c2, c3 = st.columns(3, gap="large")
    name_map = dict(zip(scheme_options["amfi_code"], scheme_options["scheme_name"], strict=False))

    with c1:
        render_section_title("Max Sharpe Allocation")
        ms = result.max_sharpe_weights.copy()
        ms["Fund Name"] = ms["Fund"].map(name_map)
        ms["Weight %"] = (ms["Weight"] * 100).round(2)
        fig = donut_chart(ms, names="Fund Name", values="Weight", title="Optimal Weights")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(ms[["Fund Name", "Weight %"]], hide_index=True, use_container_width=True)

    with c2:
        render_section_title("Min Variance Allocation")
        mv = result.min_variance_weights.copy()
        mv["Fund Name"] = mv["Fund"].map(name_map)
        mv["Weight %"] = (mv["Weight"] * 100).round(2)
        fig = donut_chart(mv, names="Fund Name", values="Weight", title="Min Variance Weights")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(mv[["Fund Name", "Weight %"]], hide_index=True, use_container_width=True)

    with c3:
        render_section_title("Correlation Matrix")
        fig = heatmap_chart(result.correlation_matrix, title="Fund Correlation")
        st.plotly_chart(fig, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        download_csv_button(ms, "Download Optimal Portfolio", "optimal_portfolio.csv", key="opt_csv")
    with col_b:
        download_csv_button(mv, "Download Min Variance Portfolio", "minimum_variance_portfolio.csv", key="minv_csv")
