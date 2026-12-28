def validate_prices(ticker, prices):
    """Stop the analysis when a series cannot be used."""
    if not prices:
        raise ValueError(f"{ticker}: no price available")

    dates = [row["date"] for row in prices]
    if len(dates) != len(set(dates)):
        raise ValueError(f"{ticker}: the same date appears twice")

    if any(row["close"] <= 0 for row in prices):
        raise ValueError(f"{ticker}: a closing price is zero or negative")
