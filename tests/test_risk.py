from math import sqrt

import pytest

from src.analytics.risk import (
    calculate_correlation,
    calculate_max_drawdown,
    calculate_volatility,
)


def make_returns(values):
    return [{"value": value} for value in values]


def make_prices(closes):
    return [{"close": close} for close in closes]


def test_volatility_is_annualised():
    returns = make_returns([1.0, -1.0, 1.0, -1.0])
    assert calculate_volatility(returns) == pytest.approx(sqrt(4 / 3) * sqrt(252))


def test_max_drawdown_uses_the_previous_peak():
    prices = make_prices([100.0, 120.0, 90.0, 130.0, 117.0])
    assert calculate_max_drawdown(prices) == pytest.approx(-25.0)


def test_rising_prices_have_no_drawdown():
    assert calculate_max_drawdown(make_prices([100.0, 101.0, 102.0])) == 0.0


def test_correlation():
    returns = make_returns([1.0, -2.0, 3.0])
    opposite = make_returns([-1.0, 2.0, -3.0])
    assert calculate_correlation(returns, returns) == pytest.approx(1.0)
    assert calculate_correlation(returns, opposite) == pytest.approx(-1.0)
