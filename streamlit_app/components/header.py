import streamlit as st
from datetime import datetime


def render_header():

    now = datetime.now()

    col1, col2 = st.columns([4, 1])

    with col1:

        st.markdown(
            """
            <div class="glass-card">
                <div class="section-title">
                    📊 Bluestock Mutual Fund Analytics
                </div>
                <div class="section-subtitle">
                    Real-Time Portfolio Intelligence & Investment Insights
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:

        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center;">
                <div class="kpi-title">Last Updated</div>
                <div class="kpi-value" style="font-size:20px;">
                    {now.strftime("%d %b %Y")}
                </div>
                <div class="kpi-change">
                    {now.strftime("%I:%M %p")}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)