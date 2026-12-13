
import logging
from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "county_health_rankings"
DATA_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

DOWNLOAD_URL = (
    "https://www.countyhealthrankings.org/sites/default/files/"
    "media/document/analytic_data2025_v3.csv"
)

TIMEOUT = 180


def download_data():
    logger.info("Downloading County Health Rankings 2025 data...")

    response = requests.get(
        DOWNLOAD_URL,
        timeout=TIMEOUT,
        headers={"User-Agent": "Wealth-Wellbeing-USA/1.0"},
    )
    response.raise_for_status()

    if not response.content:
        raise ValueError("County Health Rankings returned an empty file.")

    content_type = response.headers.get("Content-Type", "").lower()

    if "text/html" in content_type:
        raise ValueError(
            "Expected CSV but received HTML. "
            "Check the official download page for an updated URL."
        )

    return response.content


def save_raw_data(content):
    output_path = DATA_DIR / "county_health_rankings_2025.csv"

    output_path.write_bytes(content)

    logger.info("Raw CSV saved to: %s", output_path)
    logger.info("File size: %.2f MB", len(content) / (1024 * 1024))


def main():
    logger.info("Starting County Health Rankings collection...")

    content = download_data()
    save_raw_data(content)

    logger.info("County Health Rankings collection completed.")


if __name__ == "__main__":
    main()
