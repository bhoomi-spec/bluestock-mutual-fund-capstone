"""Quantitative analytics: Monte Carlo, Markowitz, and metrics."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class MonteCarloResult:
    """Monte Carlo simulation output."""

    simulations: np.ndarray
    summary: pd.DataFrame
    mean_return: float
    volatility: float
    current_nav: float
    simulation_days: int
    median_path: np.ndarray
    lower_band: np.ndarray
    upper_band: np.ndarray
    final_values: np.ndarray


def run_monte_carlo(
    nav_series: pd.Series,
    simulation_days: int = 252 * 5,
    num_simulations: int = 10_000,
    seed: int | None = 42,
) -> MonteCarloResult:
    """Run geometric Brownian motion Monte Carlo on NAV history."""
    if seed is not None:
        np.random.seed(seed)

    returns = nav_series.pct_change().dropna()
    mean_return = float(returns.mean())
    volatility = float(returns.std())
    current_nav = float(nav_series.iloc[-1])

    simulations = np.zeros((simulation_days, num_simulations))
    simulations[0] = current_nav

    for sim in range(num_simulations):
        for day in range(1, simulation_days):
            random_return = np.random.normal(mean_return, volatility)
            simulations[day, sim] = simulations[day - 1, sim] * (1 + random_return)

    final_values = simulations[-1]
    median_path = np.median(simulations, axis=1)
    lower_band = np.percentile(simulations, 5, axis=1)
    upper_band = np.percentile(simulations, 95, axis=1)

    years = simulation_days / 252
    expected_cagr = ((np.mean(final_values) / current_nav) ** (1 / years) - 1) * 100
    prob_gain = float(np.mean(final_values > current_nav) * 100)

    summary = pd.DataFrame(
        {
            "Metric": [
                "Current NAV",
                "Expected NAV",
                "Median NAV",
                "Minimum NAV",
                "Maximum NAV",
                "5th Percentile",
                "95th Percentile",
                "Expected CAGR (%)",
                "Probability of Gain (%)",
            ],
            "Value": [
                current_nav,
                float(np.mean(final_values)),
                float(np.median(final_values)),
                float(np.min(final_values)),
                float(np.max(final_values)),
                float(np.percentile(final_values, 5)),
                float(np.percentile(final_values, 95)),
                expected_cagr,
                prob_gain,
            ],
        }
    )

    return MonteCarloResult(
        simulations=simulations,
        summary=summary,
        mean_return=mean_return,
        volatility=volatility,
        current_nav=current_nav,
        simulation_days=simulation_days,
        median_path=median_path,
        lower_band=lower_band,
        upper_band=upper_band,
        final_values=final_values,
    )


@dataclass
class PortfolioOptimizationResult:
    """Markowitz portfolio optimization output."""

    frontier: pd.DataFrame
    max_sharpe_weights: pd.DataFrame
    min_variance_weights: pd.DataFrame
    max_sharpe_metrics: dict[str, float]
    min_variance_metrics: dict[str, float]
    correlation_matrix: pd.DataFrame
    annual_returns: pd.Series
    funds: list[int]


def run_markowitz(
    returns_df: pd.DataFrame,
    fund_codes: list[int],
    num_portfolios: int = 10_000,
    seed: int | None = 42,
) -> PortfolioOptimizationResult:
    """Simulate random portfolios and identify max Sharpe / min variance."""
    if seed is not None:
        np.random.seed(seed)

    returns = returns_df[fund_codes].dropna()
    annual_returns = returns.mean() * 252
    cov_matrix = returns.cov() * 252

    results = np.zeros((3, num_portfolios))
    weights_record: list[np.ndarray] = []

    for i in range(num_portfolios):
        weights = np.random.random(len(fund_codes))
        weights /= np.sum(weights)

        portfolio_return = float(np.sum(annual_returns * weights))
        portfolio_risk = float(
            np.sqrt(np.dot(weights.T, np.dot(cov_matrix.values, weights)))
        )
        sharpe = portfolio_return / portfolio_risk if portfolio_risk > 0 else 0.0

        results[0, i] = portfolio_risk
        results[1, i] = portfolio_return
        results[2, i] = sharpe
        weights_record.append(weights)

    frontier = pd.DataFrame(
        {
            "Risk": results[0],
            "Return": results[1],
            "Sharpe": results[2],
        }
    )

    best_idx = int(np.argmax(results[2]))
    min_idx = int(np.argmin(results[0]))

    max_sharpe_weights = pd.DataFrame(
        {"Fund": fund_codes, "Weight": weights_record[best_idx]}
    )
    min_variance_weights = pd.DataFrame(
        {"Fund": fund_codes, "Weight": weights_record[min_idx]}
    )

    max_sharpe_metrics = {
        "Risk": float(results[0, best_idx]),
        "Return": float(results[1, best_idx]),
        "Sharpe": float(results[2, best_idx]),
    }
    min_variance_metrics = {
        "Risk": float(results[0, min_idx]),
        "Return": float(results[1, min_idx]),
        "Sharpe": float(results[2, min_idx]),
    }

    return PortfolioOptimizationResult(
        frontier=frontier,
        max_sharpe_weights=max_sharpe_weights,
        min_variance_weights=min_variance_weights,
        max_sharpe_metrics=max_sharpe_metrics,
        min_variance_metrics=min_variance_metrics,
        correlation_matrix=returns.corr(),
        annual_returns=annual_returns,
        funds=fund_codes,
    )


def calculate_cagr(start_nav: float, end_nav: float, years: float) -> float:
    """Compound annual growth rate."""
    if start_nav <= 0 or years <= 0:
        return 0.0
    return (end_nav / start_nav) ** (1 / years) - 1


def format_inr(value: float, decimals: int = 2) -> str:
    """Format large INR values with Indian grouping."""
    if abs(value) >= 1e7:
        return f"₹{value / 1e7:.{decimals}f} Cr"
    if abs(value) >= 1e5:
        return f"₹{value / 1e5:.{decimals}f} L"
    return f"₹{value:,.{decimals}f}"


def format_compact(value: float, prefix: str = "") -> str:
    """Compact number formatting for KPI cards."""
    if abs(value) >= 1e6:
        return f"{prefix}{value / 1e6:.1f}M"
    if abs(value) >= 1e3:
        return f"{prefix}{value / 1e3:.1f}K"
    return f"{prefix}{value:,.2f}"
