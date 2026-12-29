import pytest

from src.analytics.performance import (
    calculate_base_100,
    calculate_cumulative_performance,
    calculate_daily_returns,
    calculate_gap_series,
    calculate_period_return,
    calculate_relative_performance,
)


def make_prices(closes):
    return [
        {"date": f"2026-01-{day:02d}", "close": close} for day, close in enumerate(closes, start=5)
    ]


def get_values(rows):
    return [row["value"] for row in rows]


def test_period_return():
    assert calculate_period_return(make_prices([200.0, 190.0, 220.0])) == pytest.approx(10.0)


def test_relative_performance_is_instrument_minus_benchmark():
    assert calculate_relative_performance(4.0, 10.0) == pytest.approx(-6.0)


def test_base_100_starts_at_100():
    base_100 = calculate_base_100(make_prices([250.0, 275.0]))

    assert get_values(base_100) == pytest.approx([100.0, 110.0])


def test_base_100_is_consistent_with_the_period_return():
    prices = make_prices([80.0, 95.0, 72.0])

    assert calculate_base_100(prices)[-1]["value"] - 100 == pytest.approx(
        calculate_period_return(prices)
    )


def test_daily_returns():
    returns = calculate_daily_returns(make_prices([100.0, 110.0, 99.0]))

    assert [row["date"] for row in returns] == ["2026-01-06", "2026-01-07"]
    assert get_values(returns) == pytest.approx([10.0, -10.0])


def test_cumulative_performance_starts_at_zero():
    base_100 = calculate_base_100(make_prices([50.0, 60.0]))

    assert get_values(calculate_cumulative_performance(base_100)) == pytest.approx([0.0, 20.0])


def test_gap_series():
    instrument = calculate_base_100(make_prices([10.0, 12.0]))
    benchmark = calculate_base_100(make_prices([1000.0, 1050.0]))

    assert get_values(calculate_gap_series(instrument, benchmark)) == pytest.approx([0.0, 15.0])
