
import logging
from pathlib import Path

import pandas as pd
import requests

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "cdc"
DATA_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Official CDC PLACES dataset: County Data, 2025 release
DATASET_ID = "i46a-9kgh"
BASE_URL = f"https://data.cdc.gov/resource/{DATASET_ID}.json"

PAGE_SIZE = 50000
TIMEOUT = 120


def collect_cdc_data():
    all_records = []
    offset = 0

    logger.info("Starting CDC PLACES data collection...")

    while True:
        params = {
            "$limit": PAGE_SIZE,
            "$offset": offset,
        }

        logger.info("Requesting records starting at offset %s...", offset)

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=TIMEOUT,
        )
        response.raise_for_status()

        records = response.json()

        if not isinstance(records, list):
            raise ValueError("Unexpected response from CDC API.")

        if not records:
            break

        all_records.extend(records)

        logger.info("Collected %s records so far.", len(all_records))

        if len(records) < PAGE_SIZE:
            break

        offset += PAGE_SIZE

    if not all_records:
        raise ValueError("CDC API returned no records.")

    df = pd.DataFrame(all_records)

    if df.empty:
        raise ValueError("CDC dataset is empty.")

    logger.info("Successfully collected %s records.", len(df))
    logger.info("Dataset contains %s columns.", len(df.columns))

    return df


def save_raw_data(df):
    output_path = DATA_DIR / "cdc_places_county_2025.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8",
    )

    logger.info("Raw CSV saved to: %s", output_path)


def main():
    df = collect_cdc_data()
    save_raw_data(df)

    print("\nFirst five records:")
    print(df.head())

    print("\nDataset information:")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())


if __name__ == "__main__":
    main()
