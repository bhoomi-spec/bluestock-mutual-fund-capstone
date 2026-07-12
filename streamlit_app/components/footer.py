import streamlit as st
from datetime import datetime


def render_footer():

    year = datetime.now().year

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="footer">

            <hr>

            <div style="display:flex;
                        justify-content:space-between;
                        align-items:center;
                        flex-wrap:wrap;
                        gap:12px;">

                <div>

                    <strong>Bluestock Mutual Fund Analytics Platform</strong>

                </div>

                <div>

                    Version 1.0

                </div>

                <div>

                    © {year} Bluestock Capstone Project

                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )