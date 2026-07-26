import pandas as pd
from datetime import datetime, timezone


def transform_crypto_data(raw_data):
    """
    Takes raw CoinGecko API data and returns a clean DataFrame
    with just Currency Name, Current Price (USD), and Timestamp.
    """
    timestamp = datetime.now(timezone.utc).isoformat()

    cleaned = [
        {
            "Currency Name": coin["name"],
            "Current Price (USD)": coin["current_price"],
            "Timestamp": timestamp
        }
        for coin in raw_data
    ]

    df = pd.DataFrame(cleaned)
    return df


if __name__ == "__main__":
    from extract import fetch_top_crypto_prices

    raw_data = fetch_top_crypto_prices()
    df = transform_crypto_data(raw_data)

    print(df)
    df.to_csv("crypto_prices.csv", index=False)
    print("\nSaved to crypto_prices.csv")
