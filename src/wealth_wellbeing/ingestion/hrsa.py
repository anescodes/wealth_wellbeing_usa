
import logging
import zipfile
from io import BytesIO
from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "hrsa"
DATA_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

DOWNLOAD_URL = (
    "https://data.hrsa.gov/DataDownload/AHRF/"
    "AHRF_2024-2025_CSV.zip"
)

TIMEOUT = 180


def download_hrsa_data():
    logger.info("Downloading HRSA AHRF 2024-2025 dataset...")

    response = requests.get(DOWNLOAD_URL, timeout=TIMEOUT)
    response.raise_for_status()

    if not response.content:
        raise ValueError("HRSA returned an empty download.")

    logger.info(
        "Downloaded %.2f MB.",
        len(response.content) / (1024 * 1024),
    )

    return response.content


def extract_csv_files(zip_content):
    logger.info("Extracting CSV files from HRSA archive...")

    with zipfile.ZipFile(BytesIO(zip_content)) as archive:
        csv_files = [
            name for name in archive.namelist()
            if name.lower().endswith(".csv")
            and not name.startswith("__MACOSX/")
        ]

        if not csv_files:
            raise ValueError("No CSV files found in HRSA ZIP archive.")

        for filename in csv_files:
            output_path = DATA_DIR / Path(filename).name

            with archive.open(filename) as source:
                output_path.write_bytes(source.read())

            logger.info("Saved: %s", output_path)

    logger.info("Extracted %s CSV files.", len(csv_files))


def main():
    logger.info("Starting HRSA data collection...")

    zip_content = download_hrsa_data()
    extract_csv_files(zip_content)

    logger.info("HRSA data collection completed successfully.")


if __name__ == "__main__":
    main()
