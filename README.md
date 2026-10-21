# Market Sentiment & Investment Detector

A Python algorithm that reads financial news headlines and generates contrarian trading signals based on market psychology. "Buy the fear, sell the greed."

## Features
- **Keyword Analysis**: Scans raw text for panic triggers (e.g., "crash", "blood") and greed triggers (e.g., "moon", "surge").
- **Live Data Ingestion**: Connects to the Alpha Vantage API to fetch real-time financial news feeds.
- **Contrarian Logic**: Automatically compares word frequencies to output direct action signals (BUY, SELL, or Wait).

## Prerequisites
- Python 3.x
- `requests` library (`pip install requests`)

## Usage
Run the script to fetch and analyze live market news:
`python Invest_Detection.py`
