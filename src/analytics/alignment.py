def index_by_date(prices):
    """Give access to each row from its date."""
    return {row["date"]: row for row in prices}


def align_series(series):
    """Keep only the dates available in every series."""
    indexed = {ticker: index_by_date(prices) for ticker, prices in series.items()}
    common_dates = sorted(set.intersection(*[set(rows) for rows in indexed.values()]))

    if not common_dates:
        raise ValueError("The series have no common date")

    return {ticker: [rows[date] for date in common_dates] for ticker, rows in indexed.items()}


def find_missing_dates(series):
    """Return, for each ticker, the dates that exist in another series only."""
    dates = {ticker: set(index_by_date(prices)) for ticker, prices in series.items()}
    all_dates = set.union(*dates.values())

    return {ticker: sorted(all_dates - known_dates) for ticker, known_dates in dates.items()}
