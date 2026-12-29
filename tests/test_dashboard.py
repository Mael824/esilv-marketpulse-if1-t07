import pytest

from src.app import dashboard
from src.app.components import build_chart
from src.app.snapshot import SOURCES, build_market_snapshot, load_series


@pytest.fixture(autouse=True)
def empty_cache():
    dashboard.get_series.cache_clear()


def test_chart_contains_three_curves():
    snapshot = build_market_snapshot(load_series("sample"), "sample")
    figure = build_chart(snapshot["results"])

    assert [trace.name for trace in figure.data] == ["JPM", "GS", "SP500"]
    assert all(trace.y[0] == 100 for trace in figure.data)


def test_unavailable_data_displays_a_message(monkeypatch):
    def fail(ticker):
        raise ValueError(f"No data for {ticker}")

    monkeypatch.setitem(SOURCES["yahoo"], "fetch", fail)
    content = dashboard.build_content("yahoo")

    assert "No data for JPM" in str(content)


def test_gap_chart_only_shows_the_two_instruments():
    snapshot = build_market_snapshot(load_series("sample"), "sample")

    figure = build_chart(snapshot["results"], "gap")

    assert [trace.name for trace in figure.data] == ["JPM", "GS"]


def test_period_control_changes_the_window():
    content = dashboard.build_content("sample", 30, "cumulative")

    assert "2026-11-02 to 2026-11-30" in str(content)


def test_risk_table_is_displayed():
    content = str(dashboard.build_content("sample"))

    assert "Volatility (annualised)" in content
    assert "Maximum drawdown" in content
