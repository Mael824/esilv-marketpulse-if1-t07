from functools import lru_cache

from dash import Dash, Input, Output, dcc, html

from src.app.components import (
    METRICS,
    build_card,
    build_chart,
    build_error,
    build_header,
    build_messages,
    build_risk_table,
)
from src.app.main import parse_source
from src.app.snapshot import build_market_snapshot, load_series
from src.config import BENCHMARK

PERIODS = {30: "1 month", 90: "3 months", 180: "6 months", 365: "1 year"}


@lru_cache
def get_series(source):
    """Download each source once. A failed download is not kept in the cache."""
    return load_series(source)


def build_controls(source):
    """Create the three dropdown menus."""
    return html.Div(
        [
            html.Label(
                [
                    "Period",
                    dcc.Dropdown(
                        id="period",
                        options=[{"label": PERIODS[days], "value": days} for days in PERIODS],
                        value=365,
                        clearable=False,
                    ),
                ]
            ),
            html.Label(
                [
                    "Metric",
                    dcc.Dropdown(
                        id="metric",
                        options=[
                            {"label": METRICS[metric]["label"], "value": metric}
                            for metric in METRICS
                        ],
                        value="base_100",
                        clearable=False,
                    ),
                ]
            ),
            html.Label(
                [
                    "Source",
                    dcc.Dropdown(
                        id="source",
                        options=[
                            {"label": "Yahoo Finance", "value": "yahoo"},
                            {"label": "Offline sample", "value": "sample"},
                        ],
                        value=source,
                        clearable=False,
                    ),
                ]
            ),
        ],
        className="controls",
    )


def build_content(source, days=365, metric="base_100"):
    """Build the results, or an error message if the data is unavailable."""
    try:
        snapshot = build_market_snapshot(get_series(source), source, days)
    except ValueError as error:
        return build_error(error)

    return html.Div(
        [
            build_header(snapshot),
            build_messages(snapshot["messages"]),
            html.Div([build_card(result) for result in snapshot["results"]], className="cards"),
            dcc.Graph(figure=build_chart(snapshot["results"], metric)),
            html.H2("Risk indicators"),
            build_risk_table(snapshot["results"]),
        ]
    )


def create_app(source):
    """Create the Dash application and its page."""
    app = Dash(__name__, title="MarketPulse")
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P(f"JPMorgan Chase and Goldman Sachs compared with the {BENCHMARK['name']}"),
            build_controls(source),
            dcc.Loading(html.Div(id="content")),
        ]
    )

    # Dash calls build_content each time one of the three menus changes.
    app.callback(
        Output("content", "children"),
        Input("source", "value"),
        Input("period", "value"),
        Input("metric", "value"),
    )(build_content)

    return app


if __name__ == "__main__":
    create_app(parse_source()).run(debug=False)
