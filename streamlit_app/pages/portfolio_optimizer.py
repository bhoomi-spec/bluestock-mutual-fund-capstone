import streamlit as st
import pandas as pd
import numpy as np

from components.visualizations import (
    scatter_chart,
    line_chart,
)

from components.kpi_cards import metric_card

from utils.helpers import (
    page_title,
    dataframe_download,
)


def portfolio_optimizer_page(data):

    page_title(

        "Portfolio Optimizer",

        "Modern Portfolio Theory & Efficient Frontier"

    )

    nav = data["nav"]

    performance = data["performance"]

    funds = performance["scheme_name"].sort_values().tolist()

    selected_funds = st.multiselect(

        "Select 5 Mutual Funds",

        funds,

        default=funds[:5]

    )

    if len(selected_funds) < 2:

        st.warning("Select at least two funds.")

        return

    selected = performance[

        performance["scheme_name"].isin(

            selected_funds

        )

    ]

    nav_data = nav.merge(

        selected[

            [

                "amfi_code",

                "scheme_name"

            ]

        ],

        on="amfi_code"

    )

    pivot = (

        nav_data

        .pivot(

            index="date",

            columns="scheme_name",

            values="nav"

        )

        .sort_index()

    )

    returns = (

        pivot

        .pct_change()

        .dropna()

    )

    mean_returns = returns.mean() * 252

    covariance = returns.cov() * 252

    weights = np.repeat(

        1 / len(selected_funds),

        len(selected_funds)

    )

    portfolio_return = np.sum(

        mean_returns * weights

    )

    portfolio_volatility = np.sqrt(

        np.dot(

            weights.T,

            np.dot(

                covariance,

                weights

            )

        )

    )

    sharpe = portfolio_return / portfolio_volatility

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(

            "Expected Return",

            f"{portfolio_return*100:.2f}%"

        )

    with c2:

        metric_card(

            "Volatility",

            f"{portfolio_volatility*100:.2f}%"

        )

    with c3:

        metric_card(

            "Sharpe Ratio",

            f"{sharpe:.2f}"

        )

    st.markdown("<br>", unsafe_allow_html=True)
    simulations = 5000

    results = np.zeros((simulations, len(selected_funds)))

    for i in range(simulations):

        w = np.random.random(len(selected_funds))

        w /= np.sum(w)

        r = np.sum(mean_returns * w)

        v = np.sqrt(

            np.dot(

                w.T,

                np.dot(

                    covariance,

                    w

                )

            )

        )

        s = r / v

        results[i] = np.append(w[:-1], 0)

        if i == 0:

            frontier = pd.DataFrame(

                columns=[

                    "Return",

                    "Volatility",

                    "Sharpe"

                ]

            )

        frontier.loc[len(frontier)] = [

            r,

            v,

            s

        ]

    fig = scatter_chart(

        frontier,

        "Volatility",

        "Return",

        "Sharpe",

        None,

        "Efficient Frontier"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)

    weights_df = pd.DataFrame({

        "Fund": selected_funds,

        "Weight (%)": weights * 100

    })

    st.subheader("Portfolio Allocation")

    st.dataframe(

        weights_df,

        use_container_width=True,

        height=250

    )

    dataframe_download(

        weights_df,

        "optimal_portfolio_weights.csv"

    )

    st.markdown("<br>", unsafe_allow_html=True)
    cumulative = (

        (1 + returns)

        .cumprod()

        - 1

    ) * 100

    st.subheader("Cumulative Returns")

    fig = line_chart(

        cumulative.reset_index().melt(

            id_vars="date",

            var_name="Fund",

            value_name="Return"

        ),

        "date",

        "Return",

        "Portfolio Growth"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Annual Statistics")

    annual_stats = pd.DataFrame({

        "Fund": returns.columns,

        "Annual Return (%)": (mean_returns.values * 100).round(2),

        "Annual Volatility (%)": (

            returns.std() * np.sqrt(252) * 100

        ).round(2),

        "Sharpe Ratio": (

            mean_returns.values

            /

            (returns.std() * np.sqrt(252)).values

        ).round(2)

    })

    st.dataframe(

        annual_stats,

        use_container_width=True,

        height=300

    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        dataframe_download(

            frontier,

            "efficient_frontier.csv"

        )

    with c2:

        dataframe_download(

            annual_stats,

            "portfolio_statistics.csv"

        )

    st.success("Portfolio optimization completed successfully.")