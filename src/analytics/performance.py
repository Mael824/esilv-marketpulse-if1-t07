def calculate_period_return(prices):
    """Return between the first and the last close, in percent."""
    first_close = prices[0]["close"]
    last_close = prices[-1]["close"]

    return (last_close / first_close - 1) * 100


def calculate_relative_performance(instrument_return, benchmark_return):
    """Gap with the benchmark, in percentage points."""
    return instrument_return - benchmark_return


def calculate_base_100(prices):
    """Rescale the prices so that the series starts at 100."""
    first_close = prices[0]["close"]

    return [{"date": row["date"], "value": row["close"] / first_close * 100} for row in prices]


def calculate_daily_returns(prices):
    """Change from one close to the next, in percent."""
    returns = []

    for index in range(1, len(prices)):
        previous_close = prices[index - 1]["close"]
        current = prices[index]
        value = (current["close"] / previous_close - 1) * 100
        returns.append({"date": current["date"], "value": value})

    return returns


def calculate_cumulative_performance(base_100):
    """Performance since the first date, in percent."""
    return [{"date": row["date"], "value": row["value"] - 100} for row in base_100]


def calculate_gap_series(instrument_base_100, benchmark_base_100):
    """Daily gap in percentage points. Both series must already be aligned."""
    return [
        {"date": instrument["date"], "value": instrument["value"] - benchmark["value"]}
        for instrument, benchmark in zip(instrument_base_100, benchmark_base_100, strict=True)
    ]
