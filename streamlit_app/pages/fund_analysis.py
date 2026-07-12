import streamlit as st

from components.visualizations import (
    line_chart,
    bar_chart,
    donut_chart,
)

from components.kpi_cards import metric_card

from utils.helpers import (
    page_title,
    dataframe_download,
)


def fund_analysis_page(data):

    page_title(

        "Fund Analysis",

        "Detailed performance and risk analysis of individual mutual funds"

    )

    performance = data["performance"]

    nav = data["nav"]

    holdings = data["holdings"]

    benchmark = data["benchmark"]

    funds = performance["scheme_name"].sort_values().unique()

    c1, c2 = st.columns([3, 1])

    with c1:

        selected_fund = st.selectbox(

            "Select Mutual Fund",

            funds

        )

    with c2:

        compare = st.checkbox(

            "Enable Comparison"

        )

    compare_fund = None

    if compare:

        compare_fund = st.selectbox(

            "Compare With",

            funds,

            index=1

        )

    selected = performance[
        performance["scheme_name"] == selected_fund
    ].iloc[0]

    amfi = selected["amfi_code"]

    nav_history = (

        nav[
            nav["amfi_code"] == amfi
        ]

        .sort_values("date")

    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(

            "3Y Return",

            f"{selected['return_3yr_pct']:.2f}%"

        )

    with c2:

        metric_card(

            "Sharpe Ratio",

            f"{selected['sharpe_ratio']:.2f}"

        )

    with c3:

        metric_card(

            "Expense Ratio",

            f"{selected['expense_ratio_pct']:.2f}%"

        )

    with c4:

        metric_card(

            "Risk Grade",

            selected["risk_grade"]

        )

    st.markdown("<br>", unsafe_allow_html=True)

    fig = line_chart(

        nav_history,

        "date",

        "nav",

        f"{selected_fund} NAV History"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        performance_metrics = selected[
            [
                "return_1yr_pct",
                "return_3yr_pct",
                "return_5yr_pct",
                "sharpe_ratio",
                "expense_ratio_pct"
            ]
        ].reset_index()

        performance_metrics.columns = [

            "Metric",

            "Value"

        ]

        fig = bar_chart(

            performance_metrics,

            "Metric",

            "Value",

            "Performance Metrics"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        risk_metrics = [

            {

                "Metric": "Sharpe Ratio",

                "Value": selected["sharpe_ratio"]

            },

            {

                "Metric": "Expense Ratio",

                "Value": selected["expense_ratio_pct"]

            },

            {

                "Metric": "3Y Return",

                "Value": selected["return_3yr_pct"]

            }

        ]

        import pandas as pd

        risk_metrics = pd.DataFrame(

            risk_metrics

        )

        fig = bar_chart(

            risk_metrics,

            "Metric",

            "Value",

            "Risk Metrics"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Fund Details")

    details = selected.to_frame().reset_index()

    details.columns = [

        "Attribute",

        "Value"

    ]

    st.dataframe(

        details,

        use_container_width=True,

        height=420

    )

    st.markdown("<br>", unsafe_allow_html=True)

    if compare:

        comparison = performance[

            performance["scheme_name"].isin(

                [

                    selected_fund,

                    compare_fund

                ]

            )

        ]

        st.subheader("Fund Comparison")

        st.dataframe(

            comparison[

                [

                    "scheme_name",

                    "fund_house",

                    "category",

                    "risk_grade",

                    "return_1yr_pct",

                    "return_3yr_pct",

                    "return_5yr_pct",

                    "sharpe_ratio",

                    "expense_ratio_pct"

                ]

            ],

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        st.subheader("Top Portfolio Holdings")

        st.dataframe(

            fund_holdings[

                [

                    "stock_name",

                    "sector",

                    "weight_pct",

                    "market_value_cr",

                    "current_price_inr"

                ]

            ],

            use_container_width=True,

            height=350

        )

    with c2:

        st.subheader("Sector Allocation")

        sector_summary = (

            fund_holdings

            .groupby("sector")["weight_pct"]

            .sum()

            .reset_index()

            .sort_values(

                "weight_pct",

                ascending=False

            )

        )

        st.dataframe(

            sector_summary,

            use_container_width=True,

            height=350

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Performance vs Benchmark")

    benchmark_table = benchmark_latest.copy()

    benchmark_table = benchmark_table.rename(

        columns={

            "index_name": "Benchmark",

            "close": "Latest Value"

        }

    )

    st.dataframe(

        benchmark_table,

        use_container_width=True,

        height=300

    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        dataframe_download(

            fund_holdings,

            f"{selected_fund}_holdings.csv"

        )

    with c2:

        dataframe_download(

            details,

            f"{selected_fund}_summary.csv"

        )
        st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Complete Fund Snapshot")

    snapshot = selected.to_frame().reset_index()

    snapshot.columns = [

        "Metric",

        "Value"

    ]

    st.dataframe(

        snapshot,

        use_container_width=True,

        height=500

    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:

        dataframe_download(

            snapshot,

            f"{selected_fund}_snapshot.csv"

        )

    with c2:

        dataframe_download(

            fund_holdings,

            f"{selected_fund}_portfolio.csv"

        )

    with c3:

        if compare:

            dataframe_download(

                comparison,

                f"{selected_fund}_comparison.csv"

            )

        else:

            dataframe_download(

                benchmark_table,

                "benchmark_snapshot.csv"

            )

    st.success("Fund analysis loaded successfully.")