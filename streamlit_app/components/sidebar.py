import streamlit as st


MENU_ITEMS = {
    "Dashboard": "🏠",
    "Fund Analysis": "📊",
    "NAV Analytics": "📈",
    "Portfolio Optimizer": "💼",
    "Monte Carlo": "🎲",
    "Benchmark": "📉",
    "Reports": "📄",
}


def render_sidebar():

    with st.sidebar:

        st.markdown(
            """
            <div class="sidebar-logo">
                <img src="https://cdn-icons-png.flaticon.com/512/2936/2936886.png">
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div class='sidebar-title'>Bluestock Analytics</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div class='sidebar-divider'></div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div class='sidebar-section'>Navigation</div>",
            unsafe_allow_html=True,
        )

        if "page" not in st.session_state:
            st.session_state.page = "Dashboard"

        for page, icon in MENU_ITEMS.items():

            if st.button(
                f"{icon}  {page}",
                key=f"nav_{page}",
                use_container_width=True,
            ):
                st.session_state.page = page

        st.markdown(
            "<div class='sidebar-divider'></div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div class='sidebar-section'>Quick Filters</div>",
            unsafe_allow_html=True,
        )

        risk = st.selectbox(
            "Risk Grade",
            [
                "All",
                "Low",
                "Moderate",
                "Moderately High",
                "High",
                "Very High",
            ],
        )

        category = st.selectbox(
            "Category",
            [
                "All",
                "Equity",
                "Debt",
                "Hybrid",
                "Index",
                "ELSS",
            ],
        )

        st.markdown(
            "<div class='sidebar-divider'></div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="footer">
                Bluestock Analytics<br>
                Version 1.0
            </div>
            """,
            unsafe_allow_html=True,
        )

    return {
        "page": st.session_state.page,
        "risk": risk,
        "category": category,
    }