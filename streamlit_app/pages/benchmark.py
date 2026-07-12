import streamlit as st
import pandas as pd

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


def benchmark_page(data):

    page_title(

        "Benchmark Analysis",

        "Compare benchmark indices and mutual fund performance"

    )

    benchmark = data["benchmark"]

    performance = data["performance"]

    indices = sorted(

        benchmark["index_name"].unique()

    )

    selected_index = st.selectbox(

        "Select Benchmark",

        indices

    )

    benchmark_df = (

        benchmark[

            benchmark["index_name"] == selected_index

        ]

        .sort_values("date")

        .copy()

    )

    benchmark_df["daily_return"] = (

        benchmark_df["close"]

        .pct_change()

        *100

    )

    benchmark_df["rolling_30"] = (

        benchmark_df["close"]

        .rolling(30)

        .mean()

    )

    latest_close = benchmark_df["close"].iloc[-1]

    total_return = (

        (

            benchmark_df["close"].iloc[-1]

            -

            benchmark_df["close"].iloc[0]

        )

        /

        benchmark_df["close"].iloc[0]

    ) * 100

    volatility = benchmark_df["daily_return"].std()

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(

            "Latest Close",

            f"{latest_close:.2f}"

        )

    with c2:

        metric_card(

            "Total Return",

            f"{total_return:.2f}%"

        )

    with c3:

        metric_card(

            "Volatility",

            f"{volatility:.2f}%"

        )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        fig = line_chart(

            benchmark_df,

            "date",

            "close",

            f"{selected_index} Performance"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        fig = line_chart(

            benchmark_df,

            "date",

            "rolling_30",

            "30-Day Rolling Average"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        monthly_returns = (

            benchmark_df

            .set_index("date")["daily_return"]

            .resample("M")

            .mean()

            .reset_index()

        )

        fig = bar_chart(

            monthly_returns,

            "date",

            "daily_return",

            "Average Monthly Returns"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        risk_distribution = (

            performance

            .groupby("risk_grade")

            .size()

            .reset_index(name="count")

        )

        fig = donut_chart(

            risk_distribution,

            "risk_grade",

            "count",

            "Fund Risk Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    top_funds = (

        performance

        .sort_values(

            "return_3yr_pct",

            ascending=False

        )

        .head(10)

    )

    st.subheader("Top Performing Mutual Funds")

    st.dataframe(

        top_funds[

            [

                "scheme_name",

                "fund_house",

                "category",

                "return_1yr_pct",

                "return_3yr_pct",

                "return_5yr_pct",

                "sharpe_ratio"

            ]

        ],

        use_container_width=True,

        height=320

    )

    st.markdown("<br>", unsafe_allow_html=True)

    benchmark_summary = pd.DataFrame({

        "Metric":[

            "Latest Close",

            "Total Return (%)",

            "Average Daily Return (%)",

            "Volatility (%)",

            "Maximum Close",

            "Minimum Close"

        ],

        "Value":[

            round(latest_close,2),

            round(total_return,2),

            round(benchmark_df["daily_return"].mean(),2),

            round(volatility,2),

            round(benchmark_df["close"].max(),2),

            round(benchmark_df["close"].min(),2)

        ]

    })

    st.subheader("Benchmark Summary")

    st.dataframe(

        benchmark_summary,

        use_container_width=True,

        height=260

    )

    st.markdown("<br>", unsafe_allow_html=True)

    dataframe_download(

        benchmark_summary,

        "benchmark_summary.csv"

    )

    st.success(

        "Benchmark analysis loaded successfully."

    )