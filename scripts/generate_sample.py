"""Generate the offline sample. The prices are synthetic, not market data."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

OUTPUT_FILE = Path("data/sample/prices.csv")
FIELDS = ["date", "ticker", "open", "high", "low", "close", "volume"]

START_DATE = date(2025, 12, 1)
END_DATE = date(2026, 11, 30)
CLOSED_DATES = {date(2025, 12, 25), date(2026, 1, 1), date(2026, 7, 3), date(2026, 11, 26)}

# One date is missing on purpose for GS, to show how the application handles it.
MISSING_ROWS = {("GS", date(2026, 3, 17))}

START_PRICES = {"JPM": 100.0, "GS": 200.0, "SP500": 1000.0}
OWN_VOLATILITY = {"JPM": 0.009, "GS": 0.011, "SP500": 0.0}
MARKET_SENSITIVITY = {"JPM": 1.1, "GS": 1.3, "SP500": 1.0}


def trading_dates():
    """List the weekdays of the period, without the closed dates."""
    current = START_DATE
    while current <= END_DATE:
        if current.weekday() < 5 and current not in CLOSED_DATES:
            yield current
        current += timedelta(days=1)


def generate_rows():
    """Simulate the prices of the three series day by day."""
    generator = random.Random(2026)
    closes = dict(START_PRICES)
    rows = []

    for day in trading_dates():
        # The same market move is used for the three series.
        market_move = generator.gauss(0.0004, 0.008)

        for ticker, previous_close in closes.items():
            own_move = generator.gauss(0, 1) * OWN_VOLATILITY[ticker]
            close = previous_close * (1 + MARKET_SENSITIVITY[ticker] * market_move + own_move)
            closes[ticker] = close

            if (ticker, day) in MISSING_ROWS:
                continue

            rows.append(
                {
                    "date": day.isoformat(),
                    "ticker": ticker,
                    "open": f"{previous_close:.2f}",
                    "high": f"{max(previous_close, close) * 1.003:.2f}",
                    "low": f"{min(previous_close, close) * 0.997:.2f}",
                    "close": f"{close:.2f}",
                    "volume": generator.randint(1_000_000, 9_000_000),
                }
            )

    return rows


def main():
    """Write the sample to the CSV file."""
    rows = generate_rows()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} rows written to {OUTPUT_FILE.as_posix()}")


if __name__ == "__main__":
    main()
