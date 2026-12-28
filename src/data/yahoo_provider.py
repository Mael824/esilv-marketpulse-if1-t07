import yfinance as yf

from src.config import INTERVAL, LOOKBACK

SOURCE_LABEL = "Yahoo Finance via yfinance"

# Our ticker -> Yahoo symbol. The rest of the project only uses our ticker.
YAHOO_SYMBOLS = {
    "JPM": "JPM",
    "GS": "GS",
    "SP500": "^GSPC",
}

PRICE_COLUMNS = ["Open", "High", "Low", "Close", "Volume"]


def normalize_history(history, ticker):
    """Convert the Yahoo table to the MarketPulse row format."""
    rows = []

    # A row with a missing price is removed, never filled with an invented value.
    for timestamp, row in history.dropna(subset=PRICE_COLUMNS).iterrows():
        rows.append(
            {
                "date": timestamp.strftime("%Y-%m-%d"),
                "ticker": ticker,
                "open": float(row["Open"]),
                "high": float(row["High"]),
                "low": float(row["Low"]),
                "close": float(row["Close"]),
                "volume": int(row["Volume"]),
            }
        )

    return rows


def fetch_yahoo_prices(ticker, period=LOOKBACK, interval=INTERVAL):
    """Download the daily prices of one ticker."""
    symbol = YAHOO_SYMBOLS[ticker]

    try:
        history = yf.Ticker(symbol).history(
            period=period,
            interval=interval,
            # Prices are adjusted for splits but not for dividends, like the index.
            auto_adjust=False,
        )
    except Exception as error:
        raise ValueError(f"Yahoo Finance request failed for {symbol}") from error

    if history.empty:
        raise ValueError(f"No Yahoo Finance data returned for {symbol}")

    return normalize_history(history, ticker)
