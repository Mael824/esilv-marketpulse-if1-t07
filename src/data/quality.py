MINIMUM_OBSERVATIONS = 200


def validate_prices(ticker, prices):
    """Stop the analysis when a series cannot be used."""
    if not prices:
        raise ValueError(f"{ticker}: no price available")

    dates = [row["date"] for row in prices]
    if len(dates) != len(set(dates)):
        raise ValueError(f"{ticker}: the same date appears twice")

    if any(row["close"] <= 0 for row in prices):
        raise ValueError(f"{ticker}: a closing price is zero or negative")


def build_quality_messages(series, missing_dates):
    """Describe the problems that do not stop the analysis."""
    messages = []

    for ticker, prices in series.items():
        if len(prices) < MINIMUM_OBSERVATIONS:
            messages.append(f"{ticker}: only {len(prices)} observations, one year is expected.")

        missing = missing_dates[ticker]
        if missing:
            examples = ", ".join(missing[:3])
            messages.append(
                f"{ticker}: {len(missing)} missing date(s) ignored in the history ({examples})."
            )

    return messages
