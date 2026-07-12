import streamlit as st
import pandas as pd
import numpy as np

from components.visualizations import (
    line_chart,
)

from components.kpi_cards import metric_card

from utils.helpers import (
    page_title,
    dataframe_download,
)


def monte_carlo_page(data):

    page_title(

        "Monte Carlo Simulation",

        "Future NAV Projection using Monte Carlo Simulation"

    )

    nav = data["nav"]

    performance = data["performance"]

    funds = performance["scheme_name"].sort_values().tolist()

    c1, c2, c3 = st.columns([3, 1, 1])

    with c1:

        selected_fund = st.selectbox(

            "Select Fund",

            funds

        )

    with c2:

        years = st.selectbox(

            "Projection",

            [1, 3, 5],

            index=2

        )

    with c3:

        simulations = st.selectbox(

            "Simulations",

            [100, 500, 1000],

            index=2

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

    nav_df["return"] = (

        nav_df["nav"]

        .pct_change()

    )

    nav_df.dropna(

        inplace=True

    )

    mu = nav_df["return"].mean()

    sigma = nav_df["return"].std()

    latest_nav = nav_df["nav"].iloc[-1]

    trading_days = years * 252

    simulated = np.zeros(

        (

            trading_days,

            simulations

        )

    )

    for i in range(simulations):

        prices = [latest_nav]

        for _ in range(trading_days):

            shock = np.random.normal(

                mu,

                sigma

            )

            prices.append(

                prices[-1]

                * (1 + shock)

            )

        simulated[:, i] = prices[1:]

    simulation_df = pd.DataFrame(

        simulated

    )

    mean_projection = simulation_df.mean(axis=1)

    lower_band = simulation_df.quantile(

        0.05,

        axis=1

    )

    upper_band = simulation_df.quantile(

        0.95,

        axis=1

    )

    projection = pd.DataFrame({

        "Day": np.arange(

            1,

            trading_days + 1

        ),

        "Mean_NAV": mean_projection,

        "Lower_95": lower_band,

        "Upper_95": upper_band

    })

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(

            "Current NAV",

            f"{latest_nav:.2f}"

        )

    with c2:

        metric_card(

            "Expected NAV",

            f"{projection['Mean_NAV'].iloc[-1]:.2f}"

        )

    with c3:

        growth = (

            (

                projection["Mean_NAV"].iloc[-1]

                -

                latest_nav

            )

            /

            latest_nav

        ) * 100

        metric_card(

            "Projected Growth",

            f"{growth:.2f}%"

        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("Mean Projection")

    fig = line_chart(

        projection,

        "Day",

        "Mean_NAV",

        f"{years}-Year Expected NAV Projection"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Simulation Confidence Bands")

    import plotly.graph_objects as go

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=projection["Day"],

            y=projection["Upper_95"],

            line=dict(width=0),

            showlegend=False

        )

    )

    fig.add_trace(

        go.Scatter(

            x=projection["Day"],

            y=projection["Lower_95"],

            fill="tonexty",

            fillcolor="rgba(124,58,237,0.20)",

            line=dict(width=0),

            name="95% Confidence Band"

        )

    )

    fig.add_trace(

        go.Scatter(

            x=projection["Day"],

            y=projection["Mean_NAV"],

            line=dict(width=3),

            name="Expected NAV"

        )

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        height=500,

        margin=dict(

            l=20,

            r=20,

            t=50,

            b=20

        )

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)

    summary = pd.DataFrame({

        "Metric":[

            "Current NAV",

            "Expected NAV",

            "Lower 95%",

            "Upper 95%",

            "Projected Growth (%)"

        ],

        "Value":[

            round(latest_nav,2),

            round(projection["Mean_NAV"].iloc[-1],2),

            round(projection["Lower_95"].iloc[-1],2),

            round(projection["Upper_95"].iloc[-1],2),

            round(growth,2)

        ]

    })

    st.subheader("Simulation Summary")

    st.dataframe(

        summary,

        use_container_width=True,

        height=220

    )

    st.markdown("<br>", unsafe_allow_html=True)

    dataframe_download(

        projection,

        "monte_carlo_projection.csv"

    )

    st.success(

        "Monte Carlo simulation completed successfully."

    )