import pytest

from src.app import snapshot


@pytest.fixture
def sample_snapshot():
    return snapshot.build_market_snapshot(snapshot.load_series("sample"), "sample")


def test_snapshot_contains_the_three_series(sample_snapshot):
    tickers = [result["ticker"] for result in sample_snapshot["results"]]

    assert tickers == ["JPM", "GS", "SP500"]


def test_all_curves_use_the_same_dates(sample_snapshot):
    curves = [[row["date"] for row in result["base_100"]] for result in sample_snapshot["results"]]

    assert curves[0] == curves[1] == curves[2]
    assert "2026-03-17" not in curves[0]


def test_benchmark_has_no_gap_with_itself(sample_snapshot):
    benchmark = sample_snapshot["results"][-1]

    assert benchmark["relative_performance"] == pytest.approx(0.0)
    assert all(row["value"] == pytest.approx(0.0) for row in benchmark["gap"])


def test_missing_date_is_reported(sample_snapshot):
    assert sample_snapshot["messages"] == [
        "GS: 1 missing date(s) ignored in the history (2026-03-17)."
    ]


def test_invalid_series_stops_the_analysis(monkeypatch):
    monkeypatch.setitem(snapshot.SOURCES["sample"], "fetch", lambda ticker: [])

    with pytest.raises(ValueError, match="JPM: no price available"):
        snapshot.load_series("sample")
