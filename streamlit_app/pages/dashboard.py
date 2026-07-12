import streamlit as st

from components.kpi_cards import render_dashboard_metrics
from components.visualizations import (
    line_chart,
    area_chart,
    bar_chart,
    donut_chart,
)

from utils.helpers import (
    page_title,
    dataframe_download,
)


def dashboard_page(data):

    page_title(

        "Dashboard",

        "Comprehensive overview of the mutual fund ecosystem"

    )

    render_dashboard_metrics(data)

    st.markdown("<br>", unsafe_allow_html=True)

    nav = data["nav"]

    performance = data["performance"]

    aum = data["aum"]

    sip = data["sip"]

    category = data["category"]

    benchmark = data["benchmark"]

    holdings = data["holdings"]

    transactions = data["transactions"]

    fund_master = data["fund_master"]

    left, right = st.columns([3, 1])

    with left:

        search = st.text_input(

            "Search Fund",

            placeholder="Enter fund name..."

        )

    with right:

        sort_by = st.selectbox(

            "Sort By",

            [

                "3Y Return",

                "Sharpe Ratio",

                "Expense Ratio"

            ]

        )

    df = performance.copy()

    if search:

        df = df[

            df["scheme_name"]

            .str.contains(

                search,

                case=False,

                na=False

            )

        ]

    if sort_by == "3Y Return":

        df = df.sort_values(

            "return_3yr_pct",

            ascending=False

        )

    elif sort_by == "Sharpe Ratio":

        df = df.sort_values(

            "sharpe_ratio",

            ascending=False

        )

    else:

        df = df.sort_values(

            "expense_ratio_pct"

        )

    c1, c2 = st.columns(2)

    with c1:

        latest_nav = (

            nav

            .sort_values("date")

            .groupby("amfi_code")

            .tail(1)

        )

        fig = area_chart(

            latest_nav,

            "date",

            "nav",

            "Latest NAV Trend"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        latest_aum = (

            aum

            .groupby("fund_house")["aum_cr"]

            .sum()

            .reset_index()

            .sort_values(

                "aum_cr",

                ascending=False

            )

            .head(10)

        )

        fig = bar_chart(

            latest_aum,

            "fund_house",

            "aum_cr",

            "Top Fund Houses by AUM"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        monthly_sip = (

            sip

            .sort_values("month")

        )

        fig = line_chart(

            monthly_sip,

            "month",

            "sip_inflow_cr",

            "Monthly SIP Inflows"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        category_flow = (

            category

            .groupby("category")["net_inflow_cr"]

            .sum()

            .reset_index()

            .sort_values(

                "net_inflow_cr",

                ascending=False

            )

        )

        fig = donut_chart(

            category_flow,

            "category",

            "net_inflow_cr",

            "Category-wise Net Inflows"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        top_returns = (

            df[

                [

                    "scheme_name",

                    "return_3yr_pct"

                ]

            ]

            .head(10)

        )

        fig = bar_chart(

            top_returns,

            "scheme_name",

            "return_3yr_pct",

            "Top 10 Funds by 3Y Return"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        top_sharpe = (

            performance

            .sort_values(

                "sharpe_ratio",

                ascending=False

            )

            .head(10)

        )

        fig = bar_chart(

            top_sharpe,

            "scheme_name",

            "sharpe_ratio",

            "Top 10 Funds by Sharpe Ratio"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Top Performing Mutual Funds")

    st.dataframe(

        df[

            [

                "scheme_name",

                "fund_house",

                "category",

                "risk_grade",

                "return_1yr_pct",

                "return_3yr_pct",

                "sharpe_ratio",

                "expense_ratio_pct"

            ]

        ],

        use_container_width=True,

        height=420,

    )

    dataframe_download(

        df,

        "top_funds.csv"

    )
    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        benchmark_latest = (

            benchmark

            .sort_values("date")

            .groupby("index_name")

            .tail(1)

        )

        fig = bar_chart(

            benchmark_latest,

            "index_name",

            "close",

            "Benchmark Performance"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        risk_return = (

            performance[

                [

                    "scheme_name",

                    "return_3yr_pct",

                    "volatility_pct"

                ]

            ]

            .dropna()

        )

        fig = scatter_chart(

            risk_return,

            "volatility_pct",

            "return_3yr_pct",

            "return_3yr_pct",

            None,

            "Risk vs Return"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        expense = (

            performance

            .sort_values(

                "expense_ratio_pct",

                ascending=False

            )

            .head(10)

        )

        fig = bar_chart(

            expense,

            "scheme_name",

            "expense_ratio_pct",

            "Highest Expense Ratio"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        risk = (

            performance

            .groupby("risk_grade")

            .size()

            .reset_index(name="count")

        )

        fig = donut_chart(

            risk,

            "risk_grade",

            "count",

            "Risk Grade Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Benchmark Summary")

    benchmark_table = (

        benchmark

        .sort_values("date")

        .groupby("index_name")

        .tail(1)

        .sort_values(

            "close",

            ascending=False

        )

    )

    st.dataframe(

        benchmark_table,

        use_container_width=True,

        height=300

    )

    dataframe_download(

        benchmark_table,

        "benchmark_summary.csv"

    )
    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        sector_weights = (

            holdings

            .groupby("sector")["weight_pct"]

            .sum()

            .reset_index()

            .sort_values(

                "weight_pct",

                ascending=False

            )

            .head(10)

        )

        fig = donut_chart(

            sector_weights,

            "sector",

            "weight_pct",

            "Top Sector Allocation"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        top_holdings = (

            holdings

            .groupby("stock_name")["weight_pct"]

            .sum()

            .reset_index()

            .sort_values(

                "weight_pct",

                ascending=False

            )

            .head(10)

        )

        fig = bar_chart(

            top_holdings,

            "stock_name",

            "weight_pct",

            "Top Portfolio Holdings"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        transaction_type = (

            transactions

            .groupby("transaction_type")

            .size()

            .reset_index(name="count")

        )

        fig = donut_chart(

            transaction_type,

            "transaction_type",

            "count",

            "Transaction Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        city_distribution = (

            transactions

            .groupby("city_tier")

            .size()

            .reset_index(name="count")

        )

        fig = bar_chart(

            city_distribution,

            "city_tier",

            "count",

            "Investor Distribution by City Tier"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Portfolio Holdings")

    holdings_table = (

        holdings

        .sort_values(

            "weight_pct",

            ascending=False

        )

    )

    st.dataframe(

        holdings_table,

        use_container_width=True,

        height=350

    )

    dataframe_download(

        holdings_table,

        "portfolio_holdings.csv"

    )
    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(

            "Datasets Loaded",

            len(data)

        )

    with c2:

        st.metric(

            "Total Investors",

            f"{transactions['investor_id'].nunique():,}"

        )

    with c3:

        st.metric(

            "Portfolio Holdings",

            f"{len(holdings):,}"

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Dataset Health")

    health = []

    for name, dataframe in data.items():

        health.append({

            "Dataset": name,

            "Rows": len(dataframe),

            "Columns": len(dataframe.columns),

            "Missing Values": int(dataframe.isna().sum().sum()),

            "Duplicate Rows": int(dataframe.duplicated().sum())

        })

    import pandas as pd

    health = pd.DataFrame(health)

    st.dataframe(

        health,

        use_container_width=True,

        height=350

    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        dataframe_download(

            performance,

            "performance_report.csv"

        )

    with c2:

        dataframe_download(

            health,

            "dataset_health_report.csv"

        )

    st.success("Dashboard loaded successfully.")