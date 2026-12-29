import plotly.graph_objects as go
from dash import html

from src.config import BENCHMARK

COLORS = {"JPM": "#257de0", "GS": "#f47230", "SP500": "#555555"}

# Each key is the name of a list of values in the snapshot results.
METRICS = {
    "base_100": {"label": "Base 100 comparison", "unit": "Base 100 (first date = 100)"},
    "cumulative": {"label": "Cumulative performance", "unit": "%"},
    "gap": {"label": f"Gap with the {BENCHMARK['name']}", "unit": "Percentage points"},
    "daily_returns": {"label": "Daily returns", "unit": "%"},
}


def build_header(snapshot):
    """Show the source, period, interval and number of dates."""
    details = [
        f"Source: {snapshot['source']}",
        f"Period: {snapshot['start_date']} to {snapshot['end_date']}",
        f"Interval: {snapshot['interval']}",
        f"Observations: {snapshot['observations']} common dates",
    ]
    return html.Ul([html.Li(detail) for detail in details], className="details")


def build_messages(messages):
    """Show the data quality warnings."""
    return html.Div([html.P(message) for message in messages], className="warnings")


def build_card(result):
    """Show the main figures of one series."""
    if result["ticker"] == BENCHMARK["ticker"]:
        comparison = "Benchmark"
    else:
        comparison = f"{result['relative_performance']:+.2f} pts vs {BENCHMARK['name']}"

    return html.Div(
        [
            html.H2(f"{result['ticker']} - {result['name']}"),
            html.P(f"{result['period_return']:+.2f}%", className="return"),
            html.P(comparison),
            html.P(f"Last close: {result['last_close']:,.2f} {result['unit']}"),
            html.P(result["market"], className="market"),
        ],
        className="card",
        style={"borderTopColor": COLORS[result["ticker"]]},
    )


def build_risk_table(results):
    """Show the risk indicators of the three series."""
    columns = [
        "Series",
        "Volatility (annualised)",
        "Maximum drawdown",
        f"Correlation with the {BENCHMARK['name']}",
    ]
    rows = [
        html.Tr(
            [
                html.Td(result["ticker"]),
                html.Td(f"{result['volatility']:.2f}%"),
                html.Td(f"{result['max_drawdown']:.2f}%"),
                html.Td(f"{result['correlation']:.2f}"),
            ]
        )
        for result in results
    ]

    table = html.Table(
        [html.Thead(html.Tr([html.Th(column) for column in columns])), html.Tbody(rows)]
    )

    return html.Div(table, className="table")


def build_chart(results, metric="base_100"):
    """Draw one curve per series."""
    figure = go.Figure()

    for result in results:
        # The gap of the benchmark with itself is always zero.
        if metric == "gap" and result["ticker"] == BENCHMARK["ticker"]:
            continue

        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in result[metric]],
                y=[row["value"] for row in result[metric]],
                mode="lines",
                name=result["ticker"],
                line={"color": COLORS[result["ticker"]], "width": 2},
            )
        )

    figure.update_layout(
        title=METRICS[metric]["label"],
        yaxis_title=METRICS[metric]["unit"],
        yaxis_tickformat=".1f",
        hovermode="x unified",
        template="plotly_white",
        legend={"orientation": "h", "y": 1.08},
    )
    return figure


def build_error(error):
    """Show a message instead of the results."""
    return html.Div(
        [
            html.H2("Data unavailable"),
            html.P(str(error)),
            html.P("Check your connection, or select the offline sample."),
        ],
        className="error",
    )
