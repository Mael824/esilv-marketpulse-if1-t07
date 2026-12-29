from datetime import date, timedelta


def filter_period(prices, days):
    """Keep the last calendar days, counted from the last available date."""
    last_date = date.fromisoformat(prices[-1]["date"])
    first_date = (last_date - timedelta(days=days)).isoformat()

    return [row for row in prices if row["date"] >= first_date]
