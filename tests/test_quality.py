import pytest

from src.data.quality import build_quality_messages, validate_prices


def make_prices(count, close=100.0):
    return [{"date": f"day-{number}", "close": close} for number in range(count)]


def test_valid_prices_are_accepted():
    validate_prices("JPM", make_prices(3))


def test_empty_series_is_rejected():
    with pytest.raises(ValueError, match="JPM: no price available"):
        validate_prices("JPM", [])


def test_duplicate_date_is_rejected():
    with pytest.raises(ValueError, match="appears twice"):
        validate_prices("JPM", make_prices(2) + make_prices(1))


def test_zero_price_is_rejected():
    with pytest.raises(ValueError, match="zero or negative"):
        validate_prices("JPM", make_prices(2, close=0.0))


def test_complete_series_has_no_message():
    assert build_quality_messages({"JPM": make_prices(250)}, {"JPM": []}) == []


def test_short_history_and_missing_dates_are_reported():
    messages = build_quality_messages({"GS": make_prices(20)}, {"GS": ["2026-03-17"]})

    assert messages == [
        "GS: only 20 observations, one year is expected.",
        "GS: 1 missing date(s) ignored in the history (2026-03-17).",
    ]
