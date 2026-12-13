# Wealth & Wellbeing USA

### Exploring the Relationship Between Wealth, Inequality, Public Safety, and Healthcare Across US Counties

## Overview

**Wealth & Wellbeing USA** is a data science project that investigates the relationship between socioeconomic conditions, public safety, healthcare accessibility, and population health across counties in the United States.

The project aims to understand whether counties with higher household incomes and stronger socioeconomic conditions tend to experience:

- Lower poverty and unemployment rates.
- Better public safety outcomes.
- Greater access to healthcare services.
- Better population health indicators.

Rather than assuming that wealth automatically leads to better outcomes, this project seeks to identify patterns, correlations, disparities, and exceptions across different US counties.

## Research Questions

1. Are wealthier counties generally healthier than less wealthy counties?
2. Is household income associated with lower crime rates?
3. Does healthcare availability correlate with better population health?
4. How do poverty, education, and unemployment relate to public safety?
5. Which counties demonstrate strong socioeconomic conditions but unexpectedly poor health or safety outcomes?
6. Can counties be grouped into distinct socioeconomic and wellbeing profiles?

## Geographic Scope

- **Country:** United States.
- **Unit of analysis:** Counties and county-equivalents.
- **Geographic identifier:** Five-digit county FIPS code.
- **Time coverage:** Determined by the availability and compatibility of each dataset.

Different datasets may cover different reporting periods. Their reference years and geographic coverage will be documented before integration.

## Data Sources

The project will use publicly available data from official US government and research sources.

| Source | Data |
|---|---|
| US Census Bureau – ACS | Household income, poverty, education, unemployment, population |
| FBI Crime Data Explorer | Violent crime and property crime |
| CDC PLACES | Diabetes, obesity, smoking, high blood pressure |
| HRSA – AHRF | Physicians, hospitals, healthcare workforce |
| County Health Rankings | Additional health and socioeconomic indicators |

Official sources:

- [US Census Bureau](https://www.census.gov/data/developers/data-sets/acs-5year.html)
- [FBI Crime Data Explorer](https://cde.ucr.cjis.gov/)
- [CDC PLACES](https://www.cdc.gov/places/)
- [HRSA Area Health Resources Files](https://data.hrsa.gov/topics/health-workforce/ahrf)
- [County Health Rankings](https://www.countyhealthrankings.org/)

## Methodology

The project follows a structured data science workflow.

### 1. Data Collection

Collect datasets from official sources using APIs and downloadable CSV/ZIP files.

### 2. Data Validation

Evaluate:
- Missing values.
- Duplicate records.
- Invalid observations.
- Geographic coverage.
- Reporting periods.
- Data consistency.

### 3. Data Cleaning and Processing

- Standardize column names.
- Convert data types.
- Handle missing values appropriately.
- Construct standardized five-digit county FIPS identifiers.
- Calculate relevant socioeconomic and health indicators.

### 4. Data Integration

Combine datasets using county FIPS codes while documenting differences in reporting years, definitions, and geographic coverage.

### 5. Exploratory Data Analysis

Use descriptive statistics and visualizations to investigate distributions, trends, and relationships.

### 6. Statistical Analysis

Planned techniques:

- Correlation analysis.
- Hypothesis testing.
- Linear regression.
- Principal Component Analysis (PCA).
- Clustering and county segmentation.

### 7. Geospatial Analysis

Explore geographic differences and spatial patterns across US counties using maps.

### 8. Reporting and Dashboard

Present findings through visualizations, a final analytical report, and an interactive dashboard.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Data collection | Requests, REST APIs |
| Statistics | SciPy, Statsmodels |
| Machine Learning | Scikit-learn |
| Visualization | Matplotlib, Seaborn, Plotly |
| Geospatial analysis | GeoPandas, Folium |
| Development | Jupyter Notebook |
| Dashboard | Streamlit |
| Testing and quality | Pytest, Ruff |
| Version control | Git, GitHub |

## Project Structure

```text
wealth_wellbeing_usa/
│
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── final/
│
├── docs/
│   ├── data_sources.md
│   ├── data_dictionary.md
│   └── methodology.md
│
├── notebooks/
│   ├── 01_data_quality_audit.ipynb
│   ├── 02_socioeconomic_analysis.ipynb
│   ├── 03_crime_analysis.ipynb
│   ├── 04_healthcare_analysis.ipynb
│   ├── 05_integrated_eda.ipynb
│   ├── 06_statistical_modeling.ipynb
│   └── 07_county_segmentation.ipynb
│
├── src/
│   └── wealth_wellbeing/
│       ├── __init__.py
│       ├── config.py
│       │
│       ├── ingestion/
│       │   ├── __init__.py
│       │   ├── census.py
│       │   ├── fbi.py
│       │   ├── cdc.py
│       │   ├── hrsa.py
│       │   └── county_health_rankings.py
│       │
│       ├── validation/
│       │   ├── __init__.py
│       │   ├── schemas.py
│       │   └── quality_checks.py
│       │
│       ├── processing/
│       │   ├── __init__.py
│       │   ├── cleaning.py
│       │   ├── geography.py
│       │   ├── features.py
│       │   └── integration.py
│       │
│       ├── analysis/
│       │   ├── __init__.py
│       │   ├── descriptive.py
│       │   ├── statistical.py
│       │   └── clustering.py
│       │
│       └── visualization/
│           ├── __init__.py
│           ├── charts.py
│           └── maps.py
│
├── dashboards/
├── reports/
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Data Management

The project separates datasets into four stages:

| Directory | Purpose |
|---|---|
| `data/raw/` | Original downloaded datasets |
| `data/interim/` | Intermediate transformations |
| `data/processed/` | Cleaned and standardized datasets |
| `data/final/` | Integrated datasets ready for analysis |

Original raw datasets will remain unchanged to preserve reproducibility.

Large datasets and sensitive configuration files will not be committed to GitHub.

## Responsible Data Analysis

This project recognizes several methodological limitations:

- Correlation does not imply causation.
- Missing crime reports must not be interpreted as zero crime.
- Different datasets may have different reporting periods and coverage.
- Healthcare availability does not necessarily represent healthcare quality.
- Statistical estimates may contain uncertainty.
- County-level patterns cannot automatically be generalized to individuals (ecological fallacy).

These limitations will be considered throughout the analysis and interpretation of results.

## Project Roadmap

- [x] Define research objectives and questions.
- [x] Design the initial project architecture.
- [ ] Implement data collection modules.
- [ ] Collect socioeconomic datasets.
- [ ] Collect crime datasets.
- [ ] Collect healthcare and public health datasets.
- [ ] Perform data quality audits.
- [ ] Clean and standardize datasets.
- [ ] Integrate datasets using county FIPS.
- [ ] Perform exploratory data analysis.
- [ ] Conduct statistical analysis.
- [ ] Perform clustering and PCA.
- [ ] Develop geospatial visualizations.
- [ ] Build an interactive dashboard.
- [ ] Publish the final analytical report.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/wealth_wellbeing_usa.git
cd wealth_wellbeing_usa
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Configure environment variables by copying `.env.example` to `.env` and adding the required API credentials.

## Project Status

**Status:** Initial development — Data Collection

The project is currently focused on implementing reliable data ingestion pipelines and documenting the provenance, coverage, and quality of each dataset.

## Contact

**Anes Abdelmounaim Touati**

- **Email:** [anes.abdelmounaim.touati@gmail.com](mailto:anes.abdelmounaim.touati@gmail.com)
- **Portfolio:** [anestouati.tech](https://anestouati.tech)

Feel free to reach out for research discussions, collaboration, or feedback.

## License

This project is intended for educational, research, and portfolio purposes. A license will be specified once the repository's distribution terms are finalized.