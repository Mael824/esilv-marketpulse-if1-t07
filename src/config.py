INSTRUMENT_A = {
    "ticker": "JPM",
    "name": "JPMorgan Chase & Co.",
    "market": "NYSE",
    "unit": "USD",
}

INSTRUMENT_B = {
    "ticker": "GS",
    "name": "The Goldman Sachs Group, Inc.",
    "market": "NYSE",
    "unit": "USD",
}

BENCHMARK = {
    "ticker": "SP500",
    "name": "S&P 500",
    "market": "US equity index",
    "unit": "points",
}

# The benchmark stays last, it is displayed after the two instruments.
SERIES = [INSTRUMENT_A, INSTRUMENT_B, BENCHMARK]

# One year of daily prices, in the format expected by yfinance.
LOOKBACK = "1y"
INTERVAL = "1d"
