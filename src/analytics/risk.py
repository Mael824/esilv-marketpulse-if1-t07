from math import sqrt
from statistics import correlation, stdev

TRADING_DAYS = 252


def calculate_volatility(daily_returns):
    """Annualised standard deviation of the daily returns, in percent."""
    return stdev(row["value"] for row in daily_returns) * sqrt(TRADING_DAYS)


def calculate_max_drawdown(prices):
    """Largest fall from a previous peak, in percent (zero or negative)."""
    peak = prices[0]["close"]
    max_drawdown = 0.0

    for row in prices:
        peak = max(peak, row["close"])
        max_drawdown = min(max_drawdown, (row["close"] / peak - 1) * 100)

    return max_drawdown


def calculate_correlation(instrument_returns, benchmark_returns):
    """Correlation between the daily returns of two series."""
    return correlation(
        [row["value"] for row in instrument_returns],
        [row["value"] for row in benchmark_returns],
    )
