"""Application configuration and path resolution."""

from pathlib import Path
from typing import Final

ROOT_DIR: Final[Path] = Path(__file__).resolve().parent.parent
DATA_RAW: Final[Path] = ROOT_DIR / "data" / "raw"
DATA_PROCESSED: Final[Path] = ROOT_DIR / "data" / "processed"
REPORTS_DIR: Final[Path] = ROOT_DIR / "reports"
ASSETS_DIR: Final[Path] = ROOT_DIR / "assets"

APP_TITLE: Final[str] = "BLUESTOCK ANALYTICS PRO"
APP_TAGLINE: Final[str] = "Premium Mutual Fund Intelligence Platform"

# Brand palette
COLOR_PRIMARY: Final[str] = "#8B5CF6"
COLOR_SECONDARY: Final[str] = "#A78BFA"
COLOR_ACCENT: Final[str] = "#C084FC"
COLOR_BG_DARK: Final[str] = "#0B0A14"
COLOR_BG_CARD: Final[str] = "rgba(139, 92, 246, 0.08)"
COLOR_TEXT: Final[str] = "#F8FAFC"
COLOR_MUTED: Final[str] = "#94A3B8"
COLOR_SUCCESS: Final[str] = "#34D399"
COLOR_WARNING: Final[str] = "#FBBF24"
COLOR_DANGER: Final[str] = "#F87171"

PLOTLY_TEMPLATE: Final[dict] = {
    "layout": {
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(0,0,0,0)",
        "font": {"family": "Inter, system-ui, sans-serif", "color": "#E2E8F0", "size": 12},
        "margin": {"l": 48, "r": 24, "t": 48, "b": 48},
        "xaxis": {
            "gridcolor": "rgba(148, 163, 184, 0.12)",
            "zerolinecolor": "rgba(148, 163, 184, 0.2)",
        },
        "yaxis": {
            "gridcolor": "rgba(148, 163, 184, 0.12)",
            "zerolinecolor": "rgba(148, 163, 184, 0.2)",
        },
        "legend": {"bgcolor": "rgba(11, 10, 20, 0.6)", "bordercolor": "rgba(139, 92, 246, 0.3)"},
        "colorway": [
            "#8B5CF6", "#A78BFA", "#C084FC", "#6366F1", "#EC4899",
            "#14B8A6", "#F59E0B", "#EF4444", "#22D3EE", "#84CC16",
        ],
    }
}

DATASET_MAP: Final[dict[str, Path]] = {
    "fund_master": DATA_PROCESSED / "01_fund_master_clean.csv",
    "nav_history": DATA_PROCESSED / "02_nav_history_clean.csv",
    "nav_clean": DATA_PROCESSED / "clean_nav.csv",
    "aum": DATA_PROCESSED / "03_aum_by_fund_house_clean.csv",
    "sip_inflows": DATA_PROCESSED / "04_monthly_sip_inflows_clean.csv",
    "category_inflows": DATA_PROCESSED / "05_category_inflows_clean.csv",
    "folio_count": DATA_PROCESSED / "06_industry_folio_count_clean.csv",
    "performance": DATA_PROCESSED / "07_scheme_performance_clean.csv",
    "transactions": DATA_PROCESSED / "clean_transactions.csv",
    "holdings": DATA_PROCESSED / "09_portfolio_holdings_clean.csv",
    "benchmark": DATA_PROCESSED / "10_benchmark_indices_clean.csv",
}

REPORT_FILES: Final[dict[str, Path]] = {
    "sharpe_ratio": REPORTS_DIR / "sharpe_ratio.csv",
    "sortino_ratio": REPORTS_DIR / "sortino_ratio.csv",
    "cagr_comparison": REPORTS_DIR / "cagr_comparison.csv",
    "alpha_beta": REPORTS_DIR / "alpha_beta.csv",
    "fund_scorecard": REPORTS_DIR / "fund_scorecard.csv",
    "maximum_drawdown": REPORTS_DIR / "maximum_drawdown.csv",
    "tracking_error": REPORTS_DIR / "tracking_error.csv",
    "monte_carlo_summary": REPORTS_DIR / "monte_carlo_summary.csv",
    "optimal_portfolio": REPORTS_DIR / "optimal_portfolio.csv",
    "minimum_variance_portfolio": REPORTS_DIR / "minimum_variance_portfolio.csv",
}
