from src.app import dashboard
from src.app.components import build_chart
from src.app.snapshot import SOURCES, build_market_snapshot, load_series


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
