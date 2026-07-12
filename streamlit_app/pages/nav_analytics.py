import streamlit as st
import pandas as pd
import numpy as np

from components.visualizations import (
    line_chart,
    area_chart,
    histogram,
)

from components.kpi_cards import metric_card

from utils.helpers import (
    page_title,
    dataframe_download,
)


def nav_analytics_page(data):

    page_title(

        "NAV Analytics",

        "Net Asset Value trends, returns and volatility analysis"

    )

    nav = data["nav"]

    performance = data["performance"]

    funds = performance["scheme_name"].sort_values().unique()

    c1, c2, c3 = st.columns([3,2,2])

    with c1:

        selected_fund = st.selectbox(

            "Select Fund",

            funds,

            key="nav_fund"

        )

    with c2:

        start_date = st.date_input(

            "Start Date",

            nav["date"].min()

        )

    with c3:

        end_date = st.date_input(

            "End Date",

            nav["date"].max()

        )

    selected = performance[
        performance["scheme_name"] == selected_fund
    ].iloc[0]

    amfi = selected["amfi_code"]

    nav_df = (

        nav[
            nav["amfi_code"] == amfi
        ]

        .sort_values("date")

        .copy()

    )

    nav_df = nav_df[

        (nav_df["date"] >= pd.to_datetime(start_date))

        &

        (nav_df["date"] <= pd.to_datetime(end_date))

    ]

    nav_df["daily_return"] = (

        nav_df["nav"]

        .pct_change()

        *100

    )

    nav_df["rolling_30"] = (

        nav_df["nav"]

        .rolling(30)

        .mean()

    )

    nav_df["rolling_90"] = (

        nav_df["nav"]

        .rolling(90)

        .mean()

    )

    latest_nav = nav_df["nav"].iloc[-1]

    total_return = (

        (

            nav_df["nav"].iloc[-1]

            -

            nav_df["nav"].iloc[0]

        )

        /

        nav_df["nav"].iloc[0]

    ) * 100

    volatility = nav_df["daily_return"].std()

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(

            "Latest NAV",

            f"{latest_nav:.2f}"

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

    fig = line_chart(

        nav_df,

        "date",

        "nav",

        f"{selected_fund} NAV Trend"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        fig = area_chart(

            nav_df,

            "date",

            "rolling_30",

            "30-Day Rolling Average NAV"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        fig = area_chart(

            nav_df,

            "date",

            "rolling_90",

            "90-Day Rolling Average NAV"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        fig = line_chart(

            nav_df,

            "date",

            "daily_return",

            "Daily Returns (%)"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        fig = histogram(

            nav_df.dropna(),

            "daily_return",

            "Distribution of Daily Returns"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    nav_df["cumulative_return"] = (

        (1 + nav_df["daily_return"].fillna(0) / 100)

        .cumprod()

        - 1

    ) * 100

    fig = line_chart(

        nav_df,

        "date",

        "cumulative_return",

        "Cumulative Return (%)"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)
    running_max = nav_df["nav"].cummax()

    nav_df["drawdown"] = (

        (nav_df["nav"] - running_max)

        / running_max

    ) * 100

    c1, c2 = st.columns(2)

    with c1:

        fig = area_chart(

            nav_df,

            "date",

            "drawdown",

            "Drawdown Analysis (%)"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        monthly_returns = (

            nav_df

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

    st.markdown("<br>", unsafe_allow_html=True)

    nav_df["year"] = nav_df["date"].dt.year

    yearly_summary = (

        nav_df

        .groupby("year")

        .agg(

            Average_NAV=("nav", "mean"),

            Max_NAV=("nav", "max"),

            Min_NAV=("nav", "min"),

            Average_Return=("daily_return", "mean"),

            Volatility=("daily_return", "std")

        )

        .reset_index()

    )

    st.subheader("Yearly NAV Summary")

    st.dataframe(

        yearly_summary,

        use_container_width=True,

        height=300

    )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        rolling_volatility = (

            nav_df["daily_return"]

            .rolling(30)

            .std()

        )

        vol_df = pd.DataFrame({

            "date": nav_df["date"],

            "volatility": rolling_volatility

        })

        fig = line_chart(

            vol_df,

            "date",

            "volatility",

            "30-Day Rolling Volatility"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        nav_df["rolling_return_90"] = (

            nav_df["nav"]

            .pct_change(90)

            *100

        )

        fig = line_chart(

            nav_df,

            "date",

            "rolling_return_90",

            "90-Day Rolling Return"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.markdown("<br>", unsafe_allow_html=True)

    cagr = (

        (

            nav_df["nav"].iloc[-1]

            /

            nav_df["nav"].iloc[0]

        )

        **

        (

            365

            /

            (

                nav_df["date"].iloc[-1]

                -

                nav_df["date"].iloc[0]

            ).days

        )

        - 1

    ) * 100

    max_drawdown = nav_df["drawdown"].min()

    best_day = nav_df["daily_return"].max()

    worst_day = nav_df["daily_return"].min()

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(

            "CAGR",

            f"{cagr:.2f}%"

        )

    with c2:

        metric_card(

            "Max Drawdown",

            f"{max_drawdown:.2f}%"

        )

    with c3:

        metric_card(

            "Best Day",

            f"{best_day:.2f}%"

        )

    with c4:

        metric_card(

            "Worst Day",

            f"{worst_day:.2f}%"

        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("NAV Analytics Data")

    st.dataframe(

        nav_df,

        use_container_width=True,

        height=400

    )

    dataframe_download(

        nav_df,

        f"{selected_fund}_nav_analytics.csv"

    )

    st.success("NAV analytics loaded successfully.")