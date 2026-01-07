# Function to fetch current crypto prices
import requests


def get_crypto_price(crypto='bitcoin', currency='usd'):
    """
    Fetch the current price of a cryptocurrency using CoinGecko API.
    Params:
        crypto: str - crypto symbol (bitcoin, ethereum, etc.)
        currency: str - fiat currency (usd, eur, etc.)
    Returns:
        float - current price
    """
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={crypto}&vs_currencies={currency}"
    response = requests.get(url)
    data = response.json()
    return data[crypto][currency]

# Example usage:
# print(get_crypto_price('bitcoin', 'usd'))