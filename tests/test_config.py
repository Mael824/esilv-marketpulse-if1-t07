from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, SERIES


def test_three_distinct_series():
    tickers = [item["ticker"] for item in SERIES]

    assert len(tickers) == 3
    assert len(set(tickers)) == 3


def test_aapl_is_not_used():
    assert "AAPL" not in (INSTRUMENT_A["ticker"], INSTRUMENT_B["ticker"])


def test_benchmark_is_the_last_series():
    assert SERIES[-1] == BENCHMARK
