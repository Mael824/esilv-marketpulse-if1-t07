import argparse
import sys

from src.app.snapshot import SOURCES, build_market_snapshot, load_series
from src.config import BENCHMARK


def parse_source():
    """Read the --source option of the command line."""
    parser = argparse.ArgumentParser(description="MarketPulse")
    parser.add_argument("--source", choices=list(SOURCES), default="yahoo")
    return parser.parse_args().source


def display_snapshot(snapshot):
    """Print the summary in the terminal."""
    print("=== MarketPulse ===")
    print()
    print(f"Source       : {snapshot['source']}")
    print(f"Period       : {snapshot['start_date']} to {snapshot['end_date']}")
    print(f"Interval     : {snapshot['interval']}")
    print(f"Observations : {snapshot['observations']} common dates")

    for message in snapshot["messages"]:
        print(f"Warning      : {message}")

    for result in snapshot["results"]:
        print()
        print(f"{result['ticker']} - {result['name']} ({result['market']})")
        print(f"  Last close      : {result['last_close']:,.2f} {result['unit']}")
        print(f"  Period return   : {result['period_return']:+.2f}%")
        print(f"  Base 100        : 100.00 -> {result['base_100'][-1]['value']:.2f}")

        if result["ticker"] != BENCHMARK["ticker"]:
            print(
                f"  vs {BENCHMARK['name']}      : "
                f"{result['relative_performance']:+.2f} percentage points"
            )


def main():
    """Run the terminal application."""
    source = parse_source()

    try:
        snapshot = build_market_snapshot(load_series(source), source)
    except ValueError as error:
        print(f"Data unavailable: {error}")
        print("Check your connection, or run again with: --source sample")
        sys.exit(1)

    display_snapshot(snapshot)


if __name__ == "__main__":
    main()
