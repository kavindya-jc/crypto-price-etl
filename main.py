from extract import fetch_top_crypto_prices
from transform import transform_crypto_data
from load import upload_to_s3
import os
from dotenv import load_dotenv

load_dotenv()


def run_pipeline():
    print("Extracting data from CoinGecko...")
    raw_data = fetch_top_crypto_prices()

    print("Transforming data...")
    df = transform_crypto_data(raw_data)
    df.to_csv("crypto_prices.csv", index=False)

    print("Loading data to S3...")
    bucket = os.getenv("S3_BUCKET_NAME")
    upload_to_s3("crypto_prices.csv", bucket)

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()
