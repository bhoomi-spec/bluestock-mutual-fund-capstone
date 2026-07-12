from pathlib import Path

import streamlit as st
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]


def load_css():

    css = ROOT / "streamlit_app" / "assets" / "styles.css"

    with open(css, encoding="utf-8") as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True,

        )


def format_currency(value):

    if pd.isna(value):

        return "-"

    if value >= 10000000:

        return f"₹ {value/10000000:.2f} Cr"

    if value >= 100000:

        return f"₹ {value/100000:.2f} L"

    if value >= 1000:

        return f"₹ {value/1000:.2f} K"

    return f"₹ {value:,.2f}"


def format_percentage(value):

    if pd.isna(value):

        return "-"

    return f"{value:.2f}%"


def format_number(value):

    if pd.isna(value):

        return "-"

    return f"{value:,.0f}"


def success(message):

    st.success(message)


def warning(message):

    st.warning(message)


def error(message):

    st.error(message)


def info(message):

    st.info(message)


def horizontal_line():

    st.markdown("<hr>", unsafe_allow_html=True)


def page_title(title, subtitle=""):

    st.markdown(

        f"""

        <div class="glass-card">

            <div class="section-title">

                {title}

            </div>

            <div class="section-subtitle">

                {subtitle}

            </div>

        </div>

        """,

        unsafe_allow_html=True,

    )


def dataframe_download(df, filename):

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(

        "Download CSV",

        csv,

        filename,

        "text/csv",

        use_container_width=True,

    )


def filter_dataframe(df, column, value):

    if value == "All":

        return df

    return df[df[column] == value]


def top_n(df, column, n=10, ascending=False):

    return df.sort_values(

        column,

        ascending=ascending

    ).head(n)


def bottom_n(df, column, n=10):

    return df.sort_values(

        column,

        ascending=True

    ).head(n)