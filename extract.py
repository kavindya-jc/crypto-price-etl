import requests


def fetch_top_crypto_prices():
    """
    Calls CoinGecko's public API and returns raw market data
    for the top 5 cryptocurrencies by market cap.
    """
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 5,
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()  # raises an error if the request failed

    return response.json()


if __name__ == "__main__":
    data = fetch_top_crypto_prices()
    print(f"Fetched {len(data)} coins")
    print(data[0])  # peek at the first coin's raw data
