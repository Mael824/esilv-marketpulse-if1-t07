import pandas as pd
import pytest

from src.data import yahoo_provider


def make_history(closes):
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"])[: len(closes)]

    return pd.DataFrame(
        {
            "Open": closes,
            "High": closes,
            "Low": closes,
            "Close": closes,
            "Volume": [1000] * len(closes),
        },
        index=dates,
    )


class FakeTicker:
    history_result = None
    requested_symbol = None

    def __init__(self, symbol):
        FakeTicker.requested_symbol = symbol

    def history(self, **options):
        if isinstance(self.history_result, Exception):
            raise self.history_result
        return self.history_result


@pytest.fixture
def fake_yahoo(monkeypatch):
    monkeypatch.setattr(yahoo_provider.yf, "Ticker", FakeTicker)
    return FakeTicker


def test_rows_use_the_canonical_ticker(fake_yahoo):
    fake_yahoo.history_result = make_history([100.0, 101.0])

    rows = yahoo_provider.fetch_yahoo_prices("SP500")

    assert fake_yahoo.requested_symbol == "^GSPC"
    assert rows[0] == {
        "date": "2026-01-05",
        "ticker": "SP500",
        "open": 100.0,
        "high": 100.0,
        "low": 100.0,
        "close": 100.0,
        "volume": 1000,
    }


def test_missing_prices_are_removed():
    history = make_history([100.0, None, 102.0])

    rows = yahoo_provider.normalize_history(history, "JPM")

    assert [row["date"] for row in rows] == ["2026-01-05", "2026-01-07"]


def test_empty_answer_raises_an_error(fake_yahoo):
    fake_yahoo.history_result = make_history([])

    with pytest.raises(ValueError, match="No Yahoo Finance data"):
        yahoo_provider.fetch_yahoo_prices("GS")


def test_network_failure_raises_an_error(fake_yahoo):
    fake_yahoo.history_result = ConnectionError("no internet")

    with pytest.raises(ValueError, match="request failed for GS"):
        yahoo_provider.fetch_yahoo_prices("GS")
