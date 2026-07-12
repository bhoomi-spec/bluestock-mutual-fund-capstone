import streamlit as st

from components.loader import load_data
from components.sidebar import render_sidebar
from components.header import render_header
from components.footer import render_footer

from utils.helpers import load_css

from pages.dashboard import dashboard_page
from pages.fund_analysis import fund_analysis_page
from pages.nav_analytics import nav_analytics_page
from pages.portfolio_optimizer import portfolio_optimizer_page
from pages.monte_carlo import monte_carlo_page
from pages.benchmark import benchmark_page
from pages.reports import reports_page


st.set_page_config(

    page_title="Bluestock Mutual Fund Analytics",

    page_icon="📊",

    layout="wide",

    initial_sidebar_state="expanded"

)

load_css()

data = load_data()

state = render_sidebar()

render_header()

page = state["page"]


if page == "Dashboard":

    dashboard_page(data)

elif page == "Fund Analysis":

    fund_analysis_page(data)

elif page == "NAV Analytics":

    nav_analytics_page(data)

elif page == "Portfolio Optimizer":

    portfolio_optimizer_page(data)

elif page == "Monte Carlo":

    monte_carlo_page(data)

elif page == "Benchmark":

    benchmark_page(data)

elif page == "Reports":

    reports_page(data)

else:

    dashboard_page(data)

render_footer()