# Automated Daily Crypto Price Ingestion (Batch ETL)

A batch ETL pipeline that fetches daily cryptocurrency prices, cleans them, and lands them in AWS S3 — automated daily via GitHub Actions.

## The Scenario

A financial firm wants to analyze long-term market trends over time by tracking the daily closing prices of the top 5 cryptocurrencies. This project builds the automated batch pipeline that makes that possible - transforming raw API data into structured cloud storage with zero manual steps once deployed.

## Engineering Design Choices

Why Batch over Streaming? While crypto prices fluctuate second-by-second, our business goal is long-term, macro-trend analysis over months and years. Building a real-time streaming architecture (like Kafka or Kinesis) would introduce unnecessary infrastructure costs and operational overhead. A daily batch snapshot is the most efficient and cost-effective approach for historical trend analysis.

## Architecture

```
CoinGecko API  →  Python (requests)  →  pandas (clean)  →  boto3  →  AWS S3
                                                                        ↑
                                                    GitHub Actions (daily schedule)
```

## Tech Stack

- **Python 3.12**
- **requests** — API calls to CoinGecko
- **pandas** — data cleaning and transformation
- **boto3** — AWS SDK for Python
- **AWS S3** — cloud object storage (data lake)
- **GitHub Actions** — scheduling and automation (CI/CD-style)

## How It Works

1. **Extract** — Pulls the top 5 cryptocurrencies by market cap daily from CoinGecko's free public API.
2. **Transform** — Cleans the raw API response down to just `Currency Name`, `Current Price (USD)`, and `Timestamp` using pandas.
3. **Load** — Uploads the resulting CSV file to an AWS S3 bucket via boto3.
4. **Automate** — A GitHub Actions workflow runs the full pipeline daily on a schedule (also triggerable manually for testing).

## Screenshots

**GitHub Actions — successful scheduled run**
![GitHub Actions successful run](Screenshots/actions-success-run.PNG)

**Workflow logs — pipeline stages executing**
![Workflow execution logs](Screenshots/actions-run-logs.PNG)

**S3 bucket — uploaded CSV with timestamp**
![S3 bucket with uploaded file](Screenshots/s3-bucket-upload.PNG)

**GitHub Secrets — configured for the workflow**
![GitHub repository secrets](Screenshots/github-secrets-config.PNG)

## Setup / Run Locally

```bash
git clone https://github.com/kavindya-jc/crypto-price-etl.git
cd crypto-price-etl
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
AWS_ACCESS_KEY_ID=your_access_key_here
AWS_SECRET_ACCESS_KEY=your_secret_key_here
AWS_REGION=ap-south-1
S3_BUCKET_NAME=your_bucket_name_here
```

Run the full pipeline:

```bash
python main.py
```

## Automation Setup

This pipeline runs automatically once a day via a GitHub Actions workflow (`.github/workflows/daily_run.yml`). To replicate:

1. Add your AWS credentials as **Repository Secrets** (Settings → Secrets and variables → Actions)
2. The workflow installs dependencies and runs `main.py` on the schedule defined in the YAML file
3. Runs can also be triggered manually from the **Actions** tab for testing

## What I Learned

- How to apply the principle of least privilege using IAM users and scoped access keys instead of root credentials
- The difference between local secrets management (`.env`) and cloud-based secrets (GitHub Actions Secrets)
- How to schedule recurring automation using cron syntax in GitHub Actions
- How to parse and clean a real-world, deeply nested API response into a minimal, analysis-ready dataset

## Project Status

Completed as a hands-on learning project. AWS resources (S3 bucket, IAM user) were torn down after documentation to stay within AWS Free Tier limits — see the screenshots above for proof of a working, automated deployment.
