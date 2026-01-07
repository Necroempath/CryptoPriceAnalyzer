from data_fetcher import get_crypto_price
from processor import process_prices
from visualizer import plot_prices
from datetime import datetime, timedelta

# Example: fetch prices for the last 5 minutes
prices = []
timestamps = []

for i in range(5):
    price = get_crypto_price('bitcoin', 'usd')
    prices.append(price)
    timestamps.append(datetime.now())

import time

time.sleep(60)  # wait 1 minute between requests

# Process and visualize
df = process_prices(prices, timestamps)
plot_prices(df)
