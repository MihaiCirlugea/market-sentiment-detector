# News Headline Signal

A small Python script that looks for panic and greed words in financial headlines and prints the *opposite* signal:
panic means BUY, greed means SELL. A learning exercise in text processing and calling an API, **not financial advice**.

## Run it

```bash
pip install -r requirements.txt

python Invest_Detection.py "Stocks crash as recession fears grow"
# BUY  | Stocks crash as recession fears grow

python Invest_Detection.py --live AAPL
```

Live news comes from [Alpha Vantage](https://www.alphavantage.co/). Without a key the script uses their `demo` key, which
covers very few requests. Set your own free key in the `ALPHAVANTAGE_API_KEY` environment variable.

## Known issues

- It only counts words. "No recession in sight" still counts as panic.
- Exact forms only: `crash` matches, `crashed` does not.
- The strategy was never tested against real prices, so there is no evidence that the signals are useful.
