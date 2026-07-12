import streamlit as st


def format_currency(value):

    if value >= 1_00_00_000:
        return f"₹ {value/1_00_00_000:.2f} Cr"

    if value >= 1_00_000:
        return f"₹ {value/1_00_000:.2f} L"

    if value >= 1_000:
        return f"₹ {value/1_000:.2f} K"

    return f"₹ {value:.2f}"


def metric_card(title, value, delta=None):

    color = "#10B981"

    if delta is not None:

        if str(delta).startswith("-"):

            color = "#EF4444"

        elif str(delta).startswith("+"):

            color = "#10B981"

        else:

            color = "#F59E0B"

    st.markdown(

        f"""
        <div class="kpi-card">

            <div class="kpi-title">
                {title}
            </div>

            <div class="kpi-value">
                {value}
            </div>

            <div
                class="kpi-change"
                style="color:{color};">

                {delta if delta else ""}

            </div>

        </div>
        """,

        unsafe_allow_html=True,

    )


def render_dashboard_metrics(data):

    performance = data["performance"]

    fund_master = data["fund_master"]

    transactions = data["transactions"]

    holdings = data["holdings"]

    total_funds = len(fund_master)

    avg_return = performance["return_3yr_pct"].mean()

    avg_sharpe = performance["sharpe_ratio"].mean()

    total_transactions = len(transactions)

    total_holdings = len(holdings)

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(

            "Total Funds",

            f"{total_funds}",

            "+0"

        )

    with c2:

        metric_card(

            "Average 3Y Return",

            f"{avg_return:.2f}%",

            "+2.4%"

        )

    with c3:

        metric_card(

            "Average Sharpe",

            f"{avg_sharpe:.2f}",

            "+0.18"

        )

    with c4:

        metric_card(

            "Transactions",

            f"{total_transactions:,}",

            f"{total_holdings:,} Holdings"

        )


def render_summary_metrics(aum_value, nav_value, sip_value, risk_score):

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(

            "Total AUM",

            format_currency(aum_value)

        )

    with c2:

        metric_card(

            "Latest NAV",

            f"{nav_value:.2f}"

        )

    with c3:

        metric_card(

            "Monthly SIP",

            format_currency(sip_value)

        )

    with c4:

        metric_card(

            "Risk Score",

            f"{risk_score:.2f}"

        )