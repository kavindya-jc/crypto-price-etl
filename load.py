import boto3
import os
from dotenv import load_dotenv

load_dotenv()  # reads variables from .env into the environment


def upload_to_s3(file_path, bucket_name, object_name=None):
    """
    Uploads a local file to the specified S3 bucket.
    """
    if object_name is None:
        object_name = os.path.basename(file_path)

    s3_client = boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION")
    )

    s3_client.upload_file(file_path, bucket_name, object_name)
    print(f"Uploaded {file_path} to s3://{bucket_name}/{object_name}")


if __name__ == "__main__":
    bucket = os.getenv("S3_BUCKET_NAME")
    upload_to_s3("crypto_prices.csv", bucket)
