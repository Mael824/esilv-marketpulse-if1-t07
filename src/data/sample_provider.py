import csv
from pathlib import Path

SOURCE_LABEL = "Offline sample (synthetic data, not market prices)"
SAMPLE_FILE = Path(__file__).resolve().parents[2] / "data" / "sample" / "prices.csv"


def normalize_price_row(row):
    """Convert the text values of a CSV row to numbers."""
    return {
        "date": row["date"],
        "ticker": row["ticker"],
        "open": float(row["open"]),
        "high": float(row["high"]),
        "low": float(row["low"]),
        "close": float(row["close"]),
        "volume": int(row["volume"]),
    }


def load_sample_prices(ticker):
    """Read the offline sample and keep one ticker."""
    with open(SAMPLE_FILE, encoding="utf-8", newline="") as file:
        rows = [normalize_price_row(row) for row in csv.DictReader(file)]

    prices = [row for row in rows if row["ticker"] == ticker]

    if not prices:
        raise ValueError(f"No sample data for {ticker}")

    return prices
