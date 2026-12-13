
import os
import logging
from pathlib import Path

import requests
import pandas as pd
from dotenv import load_dotenv


# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[3]

load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("CENSUS_API_KEY")

DATA_DIR = PROJECT_ROOT / "data" / "raw" / "census"

DATA_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# 2. LOGGING CONFIGURATION
# ==================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


# ==================================================
# 3. CENSUS API CONFIGURATION
# ==================================================

YEAR = 2024

BASE_URL = (
    f"https://api.census.gov/data/{YEAR}/acs/acs5"
)

VARIABLES = [
    "NAME",

    # Income
    "B19013_001E",
    "B19013_001M",

    # Population
    "B01003_001E",

    # Poverty
    "B17001_001E",
    "B17001_002E",

    # Education
    "B15003_001E",
    "B15003_022E",
    "B15003_023E",
    "B15003_024E",
    "B15003_025E",

    # Employment
    "B23025_003E",
    "B23025_004E",
    "B23025_005E",
]


# ==================================================
# 4. COLLECT DATA FROM CENSUS API
# ==================================================

def collect_census_data():

    if not API_KEY:
        raise ValueError(
            "CENSUS_API_KEY is missing. "
            "Check your .env file."
        )

    params = {
        "get": ",".join(VARIABLES),
        "for": "county:*",
        "in": "state:*",
        "key": API_KEY,
    }

    logger.info(
        "Requesting ACS %s 5-Year data...",
        YEAR,
    )

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=120,
    )

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list) or len(data) < 2:
        raise ValueError(
            "Unexpected response from Census API."
        )

    headers = data[0]
    rows = data[1:]

    # Check that all requested variables are present.
    expected_columns = set(VARIABLES + ["state", "county"])

    missing_columns = expected_columns - set(headers)

    if missing_columns:
        raise ValueError(
            f"Missing columns in API response: {missing_columns}"
        )

    df = pd.DataFrame(
        rows,
        columns=headers,
    )

    if df.empty:
        raise ValueError(
            "Census API returned an empty dataset."
        )

    logger.info(
        "Successfully collected %s records.",
        len(df),
    )

    return df


# ==================================================
# 5. SAVE RAW DATA AS CSV
# ==================================================

def save_raw_data(df):

    output_path = (
        DATA_DIR / f"census_acs5_{YEAR}.csv"
    )

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8",
    )

    logger.info(
        "Raw CSV saved to: %s",
        output_path,
    )


# ==================================================
# 6. MAIN EXECUTION
# ==================================================

def main():

    logger.info("Starting Census data collection...")

    df = collect_census_data()

    save_raw_data(df)

    logger.info("Data collection completed successfully.")

    print("\nFirst five records:")
    print(df.head())

    print("\nDataset information:")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())


if __name__ == "__main__":
    main()
