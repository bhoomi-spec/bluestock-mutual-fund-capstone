"""AUM Analytics page."""

from __future__ import annotations

import streamlit as st

from src.components.charts import bar_chart, line_chart, treemap_chart, waterfall_chart
from src.components.ui import download_csv_button, render_hero, render_kpi_row, render_section_title
from src.data.loader import get_data_store


def render() -> None:
    """Render AUM analytics page."""
    store = get_data_store()
    render_hero(
        "AUM Analytics",
        "Assets Under Management trends, fund house rankings, and industry growth analysis.",
        badge="AUM",
    )

    try:
        aum = store.aum
        folio = store.folio_count
    except FileNotFoundError as exc:
        st.error(str(exc))
        return

    latest_date = aum["date"].max()
    latest = aum[aum["date"] == latest_date]
    prev_dates = sorted(aum["date"].unique())
    prev = aum[aum["date"] == prev_dates[-2]] if len(prev_dates) > 1 else latest

    total_aum = latest["aum_lakh_crore"].sum()
    prev_total = prev["aum_lakh_crore"].sum()
    growth = ((total_aum - prev_total) / prev_total * 100) if prev_total else 0
    top_house = latest.loc[latest["aum_lakh_crore"].idxmax(), "fund_house"]

    render_kpi_row([
        {"label": "Total AUM (Lakh Cr)", "value": f"{total_aum:.2f}", "sub": latest_date.strftime("%d %b %Y")},
        {"label": "QoQ Growth", "value": f"{growth:+.2f}%", "sub": "Period over period"},
        {"label": "Fund Houses", "value": str(latest["fund_house"].nunique()), "sub": "Active AMCs"},
        {"label": "Top AMC", "value": top_house[:20], "sub": "By AUM"},
    ])

    render_section_title("AUM Trends")
    c1, c2 = st.columns(2, gap="large")

    with c1:
        monthly_aum = aum.groupby("date")["aum_lakh_crore"].sum().reset_index()
        fig = line_chart(monthly_aum, x="date", y="aum_lakh_crore", title="Total Industry AUM Over Time", fill=True)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        house_aum = latest.groupby("fund_house")["aum_lakh_crore"].sum().reset_index()
        fig = treemap_chart(house_aum, path=["fund_house"], values="aum_lakh_crore", title="AUM Treemap by Fund House")
        st.plotly_chart(fig, use_container_width=True)

    render_section_title("Folio Growth")
    folio_sorted = folio.sort_values("month")
    fig = line_chart(folio_sorted, x="month", y="total_folios_crore", title="Total Folios Trend", fill=False)
    st.plotly_chart(fig, use_container_width=True)

    if len(prev_dates) >= 2:
        top5 = latest.nlargest(5, "aum_lakh_crore")
        prev_top5 = prev.set_index("fund_house").reindex(top5["fund_house"])["aum_lakh_crore"].fillna(0)
        changes = (top5.set_index("fund_house")["aum_lakh_crore"] - prev_top5).tolist()
        fig = waterfall_chart(
            list(top5["fund_house"]) + ["Total"],
            changes + [sum(changes)],
            title="AUM Change — Top 5 Fund Houses",
        )
        st.plotly_chart(fig, use_container_width=True)

    download_csv_button(aum, "Download AUM Data CSV", "aum_analytics.csv", key="aum_csv")
