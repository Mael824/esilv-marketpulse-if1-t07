import pytest

from src.analytics.alignment import align_series, find_missing_dates


def make_prices(dates):
    return [{"date": date, "close": 100.0} for date in dates]


@pytest.fixture
def series():
    return {
        "JPM": make_prices(["2026-01-05", "2026-01-06", "2026-01-07"]),
        "GS": make_prices(["2026-01-05", "2026-01-07"]),
        "SP500": make_prices(["2026-01-02", "2026-01-05", "2026-01-06", "2026-01-07"]),
    }


def test_three_series_share_the_same_dates(series):
    aligned = align_series(series)

    for prices in aligned.values():
        assert [row["date"] for row in prices] == ["2026-01-05", "2026-01-07"]


def test_dates_are_sorted():
    series = {
        "JPM": make_prices(["2026-01-07", "2026-01-05"]),
        "GS": make_prices(["2026-01-05", "2026-01-07"]),
    }

    assert [row["date"] for row in align_series(series)["JPM"]] == ["2026-01-05", "2026-01-07"]


def test_no_common_date_raises_an_error():
    series = {
        "JPM": make_prices(["2026-01-05"]),
        "GS": make_prices(["2026-01-06"]),
    }

    with pytest.raises(ValueError, match="no common date"):
        align_series(series)


def test_missing_dates_are_reported(series):
    assert find_missing_dates(series) == {
        "JPM": ["2026-01-02"],
        "GS": ["2026-01-02", "2026-01-06"],
        "SP500": [],
    }
