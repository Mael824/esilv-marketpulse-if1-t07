from src.analytics.period import filter_period
from src.app.snapshot import build_market_snapshot, load_series

PRICES = [
    {"date": "2026-01-30", "close": 100.0},
    {"date": "2026-02-02", "close": 101.0},
    {"date": "2026-03-02", "close": 102.0},
    {"date": "2026-03-04", "close": 103.0},
]


def test_period_is_counted_from_the_last_date():
    dates = [row["date"] for row in filter_period(PRICES, 30)]

    assert dates == ["2026-02-02", "2026-03-02", "2026-03-04"]


def test_long_period_keeps_everything():
    assert filter_period(PRICES, 365) == PRICES


def test_base_100_restarts_at_the_beginning_of_the_period():
    snapshot = build_market_snapshot(load_series("sample"), "sample", days=30)

    assert snapshot["start_date"] == "2026-11-02"
    assert all(result["base_100"][0]["value"] == 100 for result in snapshot["results"])
