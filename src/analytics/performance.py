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
