import argparse
import os
import re
import sys

import requests

PANIC_WORDS = {"crash", "collapse", "recession", "sell", "plummet", "blood", "bankrupt"}
GREED_WORDS = {"moon", "surge", "record", "buy", "rally", "ath", "guaranteed"}


def scan_text(title):
    """Contrarian signal: panic in the headline means BUY, greed means SELL."""
    words = set(re.findall(r"[a-z]+", title.lower()))
    panic = len(words & PANIC_WORDS)
    greed = len(words & GREED_WORDS)
    if panic > greed:
        return "BUY"
    if greed > panic:
        return "SELL"
    return "WAIT"


def fetch_headlines(ticker, api_key):
    response = requests.get(
        "https://www.alphavantage.co/query",
        params={"function": "NEWS_SENTIMENT", "tickers": ticker, "apikey": api_key},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()
    if "feed" not in data:
        # Alpha Vantage answers 200 with a message when the key or the limit is wrong
        raise RuntimeError(f"No news returned: {data}")
    return [article["title"] for article in data["feed"]]


def main():
    parser = argparse.ArgumentParser(description="Contrarian signal from news headlines.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("headline", nargs="?", help="a headline to analyse")
    group.add_argument("--live", metavar="TICKER", help="fetch news for a ticker, e.g. AAPL")
    args = parser.parse_args()

    if args.live:
        try:
            headlines = fetch_headlines(args.live, os.environ.get("ALPHAVANTAGE_API_KEY", "demo"))
        except requests.RequestException as error:
            # The exception text contains the URL, and with it the API key
            sys.exit(f"Could not reach Alpha Vantage ({type(error).__name__}).")
        except RuntimeError as error:
            sys.exit(str(error))
    else:
        headlines = [args.headline]

    for headline in headlines:
        print(f"{scan_text(headline):<5}| {headline}")


if __name__ == "__main__":
    main()
