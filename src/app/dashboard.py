from dash import Dash, dcc, html

from src.app.components import (
    build_card,
    build_chart,
    build_error,
    build_header,
    build_messages,
)
from src.app.main import parse_source
from src.app.snapshot import build_market_snapshot, load_series
from src.config import BENCHMARK


def build_content(source):
    """Build the results, or an error message if the data is unavailable."""
    try:
        snapshot = build_market_snapshot(load_series(source), source)
    except ValueError as error:
        return build_error(error)

    return html.Div(
        [
            build_header(snapshot),
            build_messages(snapshot["messages"]),
            html.Div([build_card(result) for result in snapshot["results"]], className="cards"),
            dcc.Graph(figure=build_chart(snapshot["results"])),
        ]
    )


def create_app(source):
    """Create the Dash application and its page."""
    app = Dash(__name__, title="MarketPulse")
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P(f"JPMorgan Chase and Goldman Sachs compared with the {BENCHMARK['name']}"),
            build_content(source),
        ]
    )

    return app


if __name__ == "__main__":
    create_app(parse_source()).run(debug=False)
