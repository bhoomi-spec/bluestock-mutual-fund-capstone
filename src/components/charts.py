"""Plotly chart builders with consistent Bluestock styling."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from src.config import PLOTLY_TEMPLATE


def apply_theme(fig: go.Figure) -> go.Figure:
    """Apply Bluestock dark theme to a Plotly figure."""
    fig.update_layout(**PLOTLY_TEMPLATE["layout"])
    fig.update_layout(hovermode="x unified")
    return fig


def line_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    color: str | None = None,
    fill: bool = False,
) -> go.Figure:
    """Create a themed line or area chart."""
    if fill:
        fig = px.area(df, x=x, y=y, color=color, title=title)
    else:
        fig = px.line(df, x=x, y=y, color=color, title=title, markers=False)
    fig.update_traces(line=dict(width=2.5))
    return apply_theme(fig)


def bar_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    orientation: str = "v",
    color: str | None = None,
) -> go.Figure:
    """Create a themed bar chart."""
    fig = px.bar(
        df, x=x, y=y, title=title, orientation=orientation, color=color,
        color_discrete_sequence=PLOTLY_TEMPLATE["layout"]["colorway"],
    )
    fig.update_traces(marker_line_width=0, opacity=0.9)
    return apply_theme(fig)


def horizontal_bar(
    df: pd.DataFrame,
    y: str,
    x: str,
    title: str,
    top_n: int | None = None,
) -> go.Figure:
    """Create a horizontal bar chart, optionally limited to top N."""
    data = df.nlargest(top_n, x) if top_n else df
    fig = px.bar(
        data.sort_values(x),
        y=y,
        x=x,
        orientation="h",
        title=title,
        color=x,
        color_continuous_scale=["#4C1D95", "#8B5CF6", "#C084FC"],
    )
    fig.update_layout(coloraxis_showscale=False)
    return apply_theme(fig)


def bubble_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    size: str,
    color: str,
    title: str,
    hover_name: str | None = None,
) -> go.Figure:
    """Risk-return bubble scatter chart."""
    fig = px.scatter(
        df,
        x=x,
        y=y,
        size=size,
        color=color,
        hover_name=hover_name,
        title=title,
        size_max=40,
        opacity=0.85,
    )
    return apply_theme(fig)


def donut_chart(df: pd.DataFrame, names: str, values: str, title: str) -> go.Figure:
    """Create a donut/pie chart."""
    fig = px.pie(
        df, names=names, values=values, title=title, hole=0.55,
        color_discrete_sequence=PLOTLY_TEMPLATE["layout"]["colorway"],
    )
    fig.update_traces(textposition="outside", textinfo="percent+label")
    return apply_theme(fig)


def treemap_chart(df: pd.DataFrame, path: list[str], values: str, title: str) -> go.Figure:
    """Create a treemap visualization."""
    fig = px.treemap(
        df, path=path, values=values, title=title,
        color=values, color_continuous_scale=["#312E81", "#8B5CF6", "#E9D5FF"],
    )
    return apply_theme(fig)


def sunburst_chart(df: pd.DataFrame, path: list[str], values: str, title: str) -> go.Figure:
    """Create a sunburst chart."""
    fig = px.sunburst(
        df, path=path, values=values, title=title,
        color=values, color_continuous_scale=["#312E81", "#8B5CF6", "#E9D5FF"],
    )
    return apply_theme(fig)


def heatmap_chart(df: pd.DataFrame, title: str) -> go.Figure:
    """Create a correlation or matrix heatmap."""
    fig = px.imshow(
        df,
        title=title,
        color_continuous_scale=["#0B0A14", "#4C1D95", "#8B5CF6", "#C084FC", "#F5F3FF"],
        aspect="auto",
    )
    return apply_theme(fig)


def histogram_chart(series: pd.Series, title: str, nbins: int = 50) -> go.Figure:
    """Distribution histogram."""
    fig = px.histogram(
        x=series, nbins=nbins, title=title,
        color_discrete_sequence=["#8B5CF6"],
    )
    fig.update_layout(xaxis_title="Value", yaxis_title="Frequency")
    return apply_theme(fig)


def violin_chart(df: pd.DataFrame, y: str, x: str | None, title: str) -> go.Figure:
    """Violin plot for distribution comparison."""
    fig = px.violin(
        df, y=y, x=x, title=title, box=True,
        color_discrete_sequence=["#8B5CF6"],
    )
    return apply_theme(fig)


def waterfall_chart(categories: list[str], values: list[float], title: str) -> go.Figure:
    """Waterfall chart for cumulative changes."""
    fig = go.Figure(
        go.Waterfall(
            name="Flow",
            orientation="v",
            measure=["relative"] * (len(values) - 1) + ["total"],
            x=categories,
            y=values,
            connector={"line": {"color": "rgba(139, 92, 246, 0.5)"}},
            increasing={"marker": {"color": "#34D399"}},
            decreasing={"marker": {"color": "#F87171"}},
            totals={"marker": {"color": "#8B5CF6"}},
        )
    )
    fig.update_layout(title=title)
    return apply_theme(fig)


def gauge_chart(value: float, title: str, max_val: float = 100) -> go.Figure:
    """KPI gauge indicator."""
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            title={"text": title, "font": {"color": "#E2E8F0"}},
            gauge={
                "axis": {"range": [0, max_val], "tickcolor": "#94A3B8"},
                "bar": {"color": "#8B5CF6"},
                "bgcolor": "rgba(20, 16, 36, 0.5)",
                "bordercolor": "rgba(139, 92, 246, 0.3)",
                "steps": [
                    {"range": [0, max_val * 0.5], "color": "rgba(76, 29, 149, 0.3)"},
                    {"range": [max_val * 0.5, max_val * 0.8], "color": "rgba(139, 92, 246, 0.3)"},
                    {"range": [max_val * 0.8, max_val], "color": "rgba(192, 132, 252, 0.3)"},
                ],
            },
        )
    )
    return apply_theme(fig)


def radar_chart(categories: list[str], values: list[float], title: str) -> go.Figure:
    """Radar/spider chart for multi-metric comparison."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatterpolar(
            r=values + [values[0]],
            theta=categories + [categories[0]],
            fill="toself",
            fillcolor="rgba(139, 92, 246, 0.25)",
            line=dict(color="#8B5CF6", width=2),
        )
    )
    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, gridcolor="rgba(148,163,184,0.15)"),
            angularaxis=dict(gridcolor="rgba(148,163,184,0.15)"),
        ),
        title=title,
    )
    return apply_theme(fig)


def efficient_frontier(
    frontier: pd.DataFrame,
    max_sharpe: dict[str, float],
    min_var: dict[str, float],
    title: str = "Markowitz Efficient Frontier",
) -> go.Figure:
    """Plot efficient frontier with optimal portfolios highlighted."""
    fig = px.scatter(
        frontier,
        x="Risk",
        y="Return",
        color="Sharpe",
        title=title,
        color_continuous_scale=["#312E81", "#8B5CF6", "#F5F3FF"],
        opacity=0.6,
    )
    fig.add_trace(
        go.Scatter(
            x=[max_sharpe["Risk"]],
            y=[max_sharpe["Return"]],
            mode="markers+text",
            marker=dict(size=16, color="#34D399", symbol="star"),
            text=["Max Sharpe"],
            textposition="top center",
            name="Max Sharpe",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[min_var["Risk"]],
            y=[min_var["Return"]],
            mode="markers+text",
            marker=dict(size=16, color="#FBBF24", symbol="diamond"),
            text=["Min Variance"],
            textposition="bottom center",
            name="Min Variance",
        )
    )
    fig.update_layout(coloraxis_showscale=True)
    return apply_theme(fig)


def monte_carlo_chart(
    median_path,
    lower_band,
    upper_band,
    simulation_days: int,
    title: str = "Monte Carlo NAV Projection",
) -> go.Figure:
    """Monte Carlo projection with confidence bands."""
    days = list(range(simulation_days))
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=days, y=upper_band, fill=None, mode="lines",
            line=dict(width=0), showlegend=False,
        )
    )
    fig.add_trace(
        go.Scatter(
            x=days, y=lower_band, fill="tonexty", mode="lines",
            line=dict(width=0), name="90% Confidence Band",
            fillcolor="rgba(139, 92, 246, 0.15)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=days, y=median_path, mode="lines",
            line=dict(color="#8B5CF6", width=3),
            name="Median Forecast",
        )
    )
    fig.update_layout(
        title=title,
        xaxis_title="Trading Days",
        yaxis_title="Projected NAV",
    )
    return apply_theme(fig)


def monte_carlo_distribution(final_values, title: str = "Final NAV Distribution") -> go.Figure:
    """Histogram of Monte Carlo final values."""
    fig = px.histogram(
        x=final_values, nbins=60, title=title,
        color_discrete_sequence=["#8B5CF6"],
    )
    for pct, color, label in [(5, "#F87171", "P5"), (50, "#8B5CF6", "Median"), (95, "#34D399", "P95")]:
        val = float(pd.Series(final_values).quantile(pct / 100))
        fig.add_vline(x=val, line_dash="dash", line_color=color, annotation_text=label)
    return apply_theme(fig)


def multi_line_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    color: str,
    title: str,
) -> go.Figure:
    """Multi-series line chart."""
    fig = px.line(df, x=x, y=y, color=color, title=title)
    fig.update_traces(line=dict(width=2))
    return apply_theme(fig)
