from src.analytics.alignment import align_series, find_missing_dates
from src.analytics.performance import (
    calculate_base_100,
    calculate_cumulative_performance,
    calculate_daily_returns,
    calculate_gap_series,
    calculate_period_return,
    calculate_relative_performance,
)
from src.analytics.period import filter_period
from src.analytics.risk import (
    calculate_correlation,
    calculate_max_drawdown,
    calculate_volatility,
)
from src.config import BENCHMARK, SERIES
from src.data import sample_provider, yahoo_provider
from src.data.quality import build_quality_messages, validate_prices


# Both sources return the same rows, so the calculations do not change.
SOURCES = {
    "yahoo": {
        "label": yahoo_provider.SOURCE_LABEL,
        "fetch": yahoo_provider.fetch_yahoo_prices,
    },
    "sample": {
        "label": sample_provider.SOURCE_LABEL,
        "fetch": sample_provider.load_sample_prices,
    },
}


def load_series(source):
    """Load and check the prices of the three series."""
    fetch = SOURCES[source]["fetch"]
    series = {}

    for item in SERIES:
        ticker = item["ticker"]
        prices = fetch(ticker)
        validate_prices(ticker, prices)
        series[ticker] = prices

    return series


def build_result(item, prices, benchmark_prices):
    """Calculate all the indicators of one series."""
    period_return = calculate_period_return(prices)
    base_100 = calculate_base_100(prices)
    daily_returns = calculate_daily_returns(prices)

    return {
        **item,
        "last_close": prices[-1]["close"],
        "period_return": period_return,
        "relative_performance": calculate_relative_performance(
            period_return,
            calculate_period_return(benchmark_prices),
        ),
        "base_100": base_100,
        "cumulative": calculate_cumulative_performance(base_100),
        "gap": calculate_gap_series(base_100, calculate_base_100(benchmark_prices)),
        "daily_returns": daily_returns,
        "volatility": calculate_volatility(daily_returns),
        "max_drawdown": calculate_max_drawdown(prices),
        "correlation": calculate_correlation(
            daily_returns,
            calculate_daily_returns(benchmark_prices),
        ),
    }


def build_market_snapshot(series, source, days=365):
    """Prepare all the results shown in the terminal and the dashboard."""
    # Common dates first, then the selected period.
    aligned = {
        ticker: filter_period(prices, days) for ticker, prices in align_series(series).items()
    }
    benchmark_prices = aligned[BENCHMARK["ticker"]]

    return {
        "source": SOURCES[source]["label"],
        "start_date": benchmark_prices[0]["date"],
        "end_date": benchmark_prices[-1]["date"],
        "interval": "Daily",
        "observations": len(benchmark_prices),
        "messages": build_quality_messages(series, find_missing_dates(series)),
        "results": [
            build_result(item, aligned[item["ticker"]], benchmark_prices) for item in SERIES
        ],
    }
