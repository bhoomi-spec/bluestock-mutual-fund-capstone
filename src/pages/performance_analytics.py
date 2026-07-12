"""Performance Analytics — advanced metrics and scorecards."""

from __future__ import annotations

import streamlit as st

from src.components.charts import bar_chart, gauge_chart, heatmap_chart, violin_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store, load_report


def render() -> None:
    """Render performance analytics page."""
    store = get_data_store()
    render_hero(
        "Performance Analytics",
        "Sharpe, Sortino, Alpha, Beta, CAGR, drawdown analysis and fund scorecards.",
        badge="Performance",
    )

    try:
        perf = store.merged_performance()
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    render_kpi_row([
        {"label": "Avg Sharpe Ratio", "value": f"{perf['sharpe_ratio'].mean():.3f}", "sub": "Across all schemes"},
        {"label": "Avg 3Y Return", "value": f"{perf['return_3yr_pct'].mean():.2f}%", "sub": "Annualized"},
        {"label": "Avg Alpha", "value": f"{perf['alpha'].mean():.3f}", "sub": "Excess return"},
        {"label": "Schemes Tracked", "value": str(len(perf)), "sub": "Total universe"},
    ])

    tab1, tab2, tab3, tab4 = st.tabs(["Sharpe & Sortino", "Alpha & Beta", "Scorecard", "Drawdown"])

    with tab1:
        render_section_title("Risk-Adjusted Returns")
        c1, c2 = st.columns(2, gap="large")
        with c1:
            try:
                sharpe_df = load_report("sharpe_ratio")
                fig = bar_chart(
                    sharpe_df.head(15).sort_values("Sharpe Ratio"),
                    x="Sharpe Ratio", y="Scheme Name",
                    title="Top 15 Funds by Sharpe Ratio", orientation="h",
                )
                st.plotly_chart(fig, use_container_width=True)
            except FileNotFoundError:
                top_sharpe = perf.nlargest(15, "sharpe_ratio")
                fig = bar_chart(
                    top_sharpe.sort_values("sharpe_ratio"),
                    x="sharpe_ratio", y="scheme_name",
                    title="Top 15 Funds by Sharpe Ratio", orientation="h",
                )
                st.plotly_chart(fig, use_container_width=True)

        with c2:
            try:
                sortino_df = load_report("sortino_ratio")
                fig = bar_chart(
                    sortino_df.head(15).sort_values("Sortino Ratio"),
                    x="Sortino Ratio", y="Scheme Name",
                    title="Top 15 Funds by Sortino Ratio", orientation="h",
                )
                st.plotly_chart(fig, use_container_width=True)
            except FileNotFoundError:
                if "sortino_ratio" in perf.columns:
                    top_sortino = perf.nlargest(15, "sortino_ratio")
                    fig = bar_chart(
                        top_sortino.sort_values("sortino_ratio"),
                        x="sortino_ratio", y="scheme_name",
                        title="Top 15 Funds by Sortino Ratio", orientation="h",
                    )
                    st.plotly_chart(fig, use_container_width=True)

    with tab2:
        render_section_title("Alpha & Beta Analysis")
        c1, c2 = st.columns(2, gap="large")
        with c1:
            try:
                ab_df = load_report("alpha_beta")
                fig = bar_chart(
                    ab_df.head(15).sort_values("Alpha"),
                    x="Alpha", y="Scheme Name",
                    title="Top Alpha Generators", orientation="h",
                )
                st.plotly_chart(fig, use_container_width=True)
            except FileNotFoundError:
                top_alpha = perf.nlargest(15, "alpha")
                fig = bar_chart(
                    top_alpha.sort_values("alpha"),
                    x="alpha", y="scheme_name",
                    title="Top Alpha Generators", orientation="h",
                )
                st.plotly_chart(fig, use_container_width=True)

        with c2:
            fig = violin_chart(perf, y="beta", x="category", title="Beta Distribution by Category")
            st.plotly_chart(fig, use_container_width=True)

    with tab3:
        render_section_title("Fund Scorecard")
        try:
            scorecard = load_report("fund_scorecard")
            st.dataframe(scorecard.sort_values("Fund Score", ascending=False), use_container_width=True, hide_index=True)
            top = scorecard.nlargest(1, "Fund Score").iloc[0]
            fig = gauge_chart(float(top["Fund Score"]), f"Top Fund Score — {top['scheme_name'][:30]}", max_val=100)
            st.plotly_chart(fig, use_container_width=True)
            download_csv_button(scorecard, "Download Scorecard CSV", "fund_scorecard.csv", key="sc_csv")
        except FileNotFoundError:
            st.info("Pre-computed scorecard not found. Run Performance_Analytics.ipynb to generate reports.")

    with tab4:
        render_section_title("Maximum Drawdown")
        try:
            dd_df = load_report("maximum_drawdown")
            st.dataframe(dd_df, use_container_width=True, hide_index=True)
            download_csv_button(dd_df, "Download Drawdown CSV", "maximum_drawdown.csv", key="dd_csv")
        except FileNotFoundError:
            if "max_drawdown_pct" in perf.columns:
                dd = perf[["scheme_name", "max_drawdown_pct"]].sort_values("max_drawdown_pct")
                st.dataframe(dd, use_container_width=True, hide_index=True)

    try:
        cagr_df = load_report("cagr_comparison")
        render_section_title("CAGR Comparison")
        st.dataframe(cagr_df, use_container_width=True, hide_index=True)
    except FileNotFoundError:
        pass
