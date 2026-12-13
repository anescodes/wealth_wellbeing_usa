
import logging
import os
import zipfile
from io import BytesIO
from pathlib import Path

import requests
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[3]

load_dotenv(PROJECT_ROOT / ".env")

DATA_DIR = PROJECT_ROOT / "data" / "raw" / "fbi"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DOWNLOAD_URL = os.getenv("FBI_DOWNLOAD_URL")

TIMEOUT = 180

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def download_fbi_data():
    if not DOWNLOAD_URL:
        raise ValueError(
            "FBI_DOWNLOAD_URL is missing. "
            "Add the official FBI download URL to your .env file."
        )

    logger.info("Downloading FBI crime data...")

    response = requests.get(
        DOWNLOAD_URL,
        timeout=TIMEOUT,
        stream=True,
        headers={"User-Agent": "Wealth-Wellbeing-USA/1.0"},
    )
    response.raise_for_status()

    content = response.content

    if not content:
        raise ValueError("FBI returned an empty download.")

    logger.info(
        "Downloaded %.2f MB.",
        len(content) / (1024 * 1024),
    )

    return content


def save_fbi_data(content):
    if zipfile.is_zipfile(BytesIO(content)):
        logger.info("ZIP archive detected. Extracting CSV files...")

        with zipfile.ZipFile(BytesIO(content)) as archive:
            csv_files = [
                name for name in archive.namelist()
                if name.lower().endswith(".csv")
                and not name.startswith("__MACOSX/")
            ]

            if not csv_files:
                raise ValueError("No CSV files found in FBI ZIP archive.")

            for filename in csv_files:
                output_path = DATA_DIR / Path(filename).name

                with archive.open(filename) as source:
                    output_path.write_bytes(source.read())

                logger.info("Saved: %s", output_path)

    else:
        output_path = DATA_DIR / "fbi_crime_data.csv"
        output_path.write_bytes(content)

        logger.info("Raw file saved to: %s", output_path)


def main():
    logger.info("Starting FBI data collection...")

    content = download_fbi_data()
    save_fbi_data(content)

    logger.info("FBI data collection completed successfully.")


if __name__ == "__main__":
    main()
