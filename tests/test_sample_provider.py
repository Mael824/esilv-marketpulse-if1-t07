import pytest

from src.config import SERIES
from src.data.sample_provider import SOURCE_LABEL, load_sample_prices


def test_sample_contains_the_three_series():
    for item in SERIES:
        prices = load_sample_prices(item["ticker"])
        assert len(prices) > 240
        assert {row["ticker"] for row in prices} == {item["ticker"]}


def test_sample_values_are_numeric():
    row = load_sample_prices("JPM")[0]
    assert isinstance(row["close"], float)
    assert isinstance(row["volume"], int)


def test_gs_has_one_missing_date():
    jpm_dates = {row["date"] for row in load_sample_prices("JPM")}
    gs_dates = {row["date"] for row in load_sample_prices("GS")}
    assert jpm_dates - gs_dates == {"2026-03-17"}


def test_unknown_ticker_raises_an_error():
    with pytest.raises(ValueError, match="No sample data for MSFT"):
        load_sample_prices("MSFT")


def test_sample_is_not_presented_as_market_data():
    assert "not market prices" in SOURCE_LABEL
