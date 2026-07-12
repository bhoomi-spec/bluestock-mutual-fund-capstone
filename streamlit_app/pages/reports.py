import streamlit as st
from pathlib import Path
import pandas as pd

from utils.helpers import (
    page_title,
    dataframe_download,
)


def reports_page(data):

    page_title(

        "Reports",

        "Download reports generated during the analytics pipeline"

    )

    ROOT = Path(__file__).resolve().parents[2]

    REPORTS = ROOT / "reports"

    report_files = sorted(REPORTS.glob("*"))

    st.subheader("Available Reports")

    if len(report_files) == 0:

        st.warning(

            "No reports available."

        )

        return

    report_info = []

    for file in report_files:

        report_info.append({

            "Report": file.name,

            "Type": file.suffix.upper(),

            "Size (KB)": round(

                file.stat().st_size / 1024,

                2

            )

        })

    report_df = pd.DataFrame(

        report_info

    )

    st.dataframe(

        report_df,

        use_container_width=True,

        height=350

    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Download Reports")

    for file in report_files:

        with open(

            file,

            "rb"

        ) as f:

            st.download_button(

                label=f"Download {file.name}",

                data=f,

                file_name=file.name,

                mime="application/octet-stream",

                use_container_width=True,

                key=file.name

            )

    st.markdown("<br>", unsafe_allow_html=True)

    if "performance" in data:

        st.subheader("Performance Dataset")

        st.dataframe(

            data["performance"],

            use_container_width=True,

            height=350

        )

        dataframe_download(

            data["performance"],

            "performance_dataset.csv"

        )

    st.markdown("<br>", unsafe_allow_html=True)

    if "transactions" in data:

        st.subheader("Transaction Dataset")

        st.dataframe(

            data["transactions"],

            use_container_width=True,

            height=300

        )

    st.success(

        "Reports loaded successfully."

    )