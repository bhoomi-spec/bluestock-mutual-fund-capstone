"""Reports & Export page."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.components.ui import download_csv_button, render_hero, render_pdf_download, render_section_title
from src.config import REPORT_FILES, REPORTS_DIR
from src.data.loader import get_data_store


def render() -> None:
    """Render reports and export page."""
    store = get_data_store()
    render_hero(
        "Reports & Export",
        "Download pre-computed analytics reports, scorecards, and portfolio outputs.",
        badge="Reports",
    )

    validation_msg = store.validation_message()
    if validation_msg:
        st.markdown(validation_msg)

    render_section_title("Available Reports")
    available: list[tuple[str, Path]] = []
    missing: list[str] = []

    for name, path in REPORT_FILES.items():
        if path.exists():
            available.append((name, path))
        else:
            missing.append(path.name)

    if missing:
        st.warning(f"Missing report files: {', '.join(missing)}")

    selected_report = st.selectbox(
        "Select Report",
        [name for name, _ in available],
        key="report_select",
    ) if available else None

    if selected_report:
        path = REPORT_FILES[selected_report]
        import pandas as pd
        df = pd.read_csv(path)
        st.dataframe(df, use_container_width=True, hide_index=True, height=400)
        download_csv_button(df, f"Download {selected_report}.csv", f"{selected_report}.csv", key="report_csv")

    render_section_title("Portfolio Holdings")
    try:
        holdings = store.holdings
        scheme_codes = sorted(holdings["amfi_code"].unique().tolist())
        selected_code = st.selectbox("Select Fund", scheme_codes, key="hold_scheme")
        fund_holdings = holdings[holdings["amfi_code"] == selected_code]
        st.dataframe(fund_holdings, use_container_width=True, hide_index=True)
        download_csv_button(fund_holdings, "Download Holdings CSV", f"holdings_{selected_code}.csv", key="hold_csv")
    except FileNotFoundError as exc:
        st.error(str(exc))

    render_section_title("Generate PDF Report")
    try:
        perf = store.merged_performance().head(20)
        render_pdf_download(
            title="Bluestock Analytics Pro — Summary Report",
            sections=[
                ("Overview", "Bluestock Mutual Fund Analytics Platform — Industry Overview Report"),
                ("Top Performers (3Y Return)", perf[["scheme_name", "return_3yr_pct", "sharpe_ratio"]].head(10)),
            ],
            filename="bluestock_report.pdf",
            key="pdf_report",
        )
    except Exception as exc:  # noqa: BLE001
        st.error(f"Could not generate PDF: {exc}")

    render_section_title("Report Directory")
    if REPORTS_DIR.exists():
        chart_dir = REPORTS_DIR / "charts"
        st.markdown(f"**Reports path:** `{REPORTS_DIR}`")
        if chart_dir.exists():
            charts = list(chart_dir.glob("*.png"))
            if charts:
                st.markdown("**Pre-generated charts:**")
                cols = st.columns(min(len(charts), 3))
                for i, chart in enumerate(charts):
                    with cols[i % len(cols)]:
                        st.image(str(chart), caption=chart.stem.replace("_", " ").title())
