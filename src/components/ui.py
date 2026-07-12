"""Reusable UI components for Bluestock Analytics Pro."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import streamlit as st

from src.config import APP_TAGLINE, APP_TITLE, ASSETS_DIR


def inject_theme() -> None:
    """Inject premium CSS theme into the Streamlit app."""
    css_path = ASSETS_DIR / "styles.css"
    if css_path.exists():
        css = css_path.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def render_sidebar_branding() -> None:
    """Render sidebar logo and tagline."""
    st.markdown(
        f"""
        <div class="bs-nav-logo">{APP_TITLE}</div>
        <div class="bs-nav-tagline">{APP_TAGLINE}</div>
        """,
        unsafe_allow_html=True,
    )


def render_hero(title: str, subtitle: str = "", badge: str = "Live Analytics") -> None:
    """Render floating hero banner."""
    st.markdown(
        f"""
        <div class="bs-hero">
            <div class="bs-badge">{badge}</div>
            <h1 class="bs-hero-title">{title}</h1>
            <p class="bs-hero-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_row(kpis: list[dict[str, Any]]) -> None:
    """Render a row of animated KPI cards.

    Each KPI dict supports: label, value, sub (optional), delay (optional).
    """
    cards_html = ""
    for i, kpi in enumerate(kpis):
        sub = kpi.get("sub", "")
        sub_html = f'<div class="bs-kpi-sub">{sub}</div>' if sub else ""
        delay = kpi.get("delay", i * 0.05)
        cards_html += f"""
        <div class="bs-kpi-card" style="animation-delay: {delay}s">
            <div class="bs-kpi-label">{kpi['label']}</div>
            <div class="bs-kpi-value">{kpi['value']}</div>
            {sub_html}
        </div>
        """
    st.markdown(
        f'<div class="bs-kpi-grid">{cards_html}</div>',
        unsafe_allow_html=True,
    )


def render_section_title(title: str) -> None:
    """Render a section heading."""
    st.markdown(f'<div class="bs-section-title">{title}</div>', unsafe_allow_html=True)


def render_glass_container(content_html: str) -> None:
    """Wrap arbitrary HTML in a glass card."""
    st.markdown(
        f'<div class="bs-glass-card">{content_html}</div>',
        unsafe_allow_html=True,
    )


def render_error(message: str) -> None:
    """Display a styled error message."""
    st.markdown(
        f'<div class="bs-error-box">{message}</div>',
        unsafe_allow_html=True,
    )


def download_csv_button(df, label: str, filename: str, key: str | None = None) -> None:
    """Render CSV download button."""
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label=label,
        data=csv_data,
        file_name=filename,
        mime="text/csv",
        key=key,
    )


def download_pdf_report(title: str, sections: list[tuple[str, Any]], filename: str) -> bytes:
    """Generate a simple PDF report from text sections and dataframes."""
    from fpdf import FPDF

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, title, ln=True, align="C")
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 10)

    for heading, content in sections:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 8, heading, ln=True)
        pdf.set_font("Helvetica", "", 9)
        if hasattr(content, "to_string"):
            text = content.to_string(index=False, max_rows=30)
        else:
            text = str(content)
        for line in text.split("\n"):
            safe_line = line.encode("latin-1", errors="replace").decode("latin-1")
            pdf.multi_cell(0, 5, safe_line)
        pdf.ln(3)

    return pdf.output()


def render_pdf_download(
    title: str,
    sections: list[tuple[str, Any]],
    filename: str,
    button_label: str = "Download PDF Report",
    key: str | None = None,
) -> None:
    """Render PDF download button."""
    try:
        pdf_bytes = download_pdf_report(title, sections, filename)
        st.download_button(
            label=button_label,
            data=bytes(pdf_bytes),
            file_name=filename,
            mime="application/pdf",
            key=key,
        )
    except Exception as exc:  # noqa: BLE001
        render_error(f"PDF generation failed: {exc}")
