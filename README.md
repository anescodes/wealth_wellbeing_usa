# Wealth & Wellbeing USA

> A county-level data analytics project exploring the relationships between wealth, socioeconomic inequality, public safety, and healthcare across the United States.

## Project Overview

**Wealth & Wellbeing USA** is a data analytics project that investigates how economic conditions are related to crime, healthcare access, and population health across US counties.

The project combines public datasets from reliable sources, processes and analyzes the data using Python, and presents findings through visualizations, research notebooks, and an interactive dashboard.

### Main Research Question

**Are wealthier US counties generally safer and healthier, with better access to healthcare?**

The project also explores exceptions and differences between counties. It focuses on identifying statistical relationships and geographic patterns, not proving that wealth directly causes better outcomes.

## Research Objectives

1. Analyze economic conditions and income inequality across US counties.
2. Explore the relationship between wealth, poverty, and crime.
3. Study healthcare access and population health.
4. Identify counties with unexpected social and economic outcomes.
5. Group counties according to their socioeconomic characteristics.
6. Present findings through clear visualizations and statistical analysis.

## Research Questions

- Do wealthier counties have lower crime rates?
- Is poverty associated with higher crime rates?
- Do wealthier counties have better health outcomes?
- Is healthcare more accessible in wealthier counties?
- Are there wealthy counties with high crime rates or poor health outcomes?
- Are there lower-income counties with relatively good health and safety indicators?
- How do population density, education, and age affect these relationships?

## Scope and Unit of Analysis

- **Geographic coverage:** United States.
- **Unit of analysis:** Counties and county-equivalents.
- **Geographic identifier:** County FIPS code.
- **Time period:** Based on the available and compatible reporting periods of each dataset.

The initial analysis focuses on counties. Census-tract analysis may be considered in a future extension.

## Data Sources

The project uses public datasets from official and documented sources.

| Source | Purpose | Examples of data |
|---|---|---|
| US Census Bureau — ACS | Economic and demographic information | Income, poverty, education, unemployment, population |
| FBI Crime Data Explorer | Public safety | Violent crime and property crime |
| CDC PLACES | Population health | Diabetes, obesity, smoking, high blood pressure |
| HRSA — AHRF | Healthcare resources | Physicians, hospitals, healthcare workforce |
| County Health Rankings | Additional health and social indicators | Healthcare access, health outcomes, social conditions |

More information about the datasets is available in [`docs/data_sources.md`](docs/data_sources.md).

## Project Workflow

The project follows five main steps:

1. **Data Collection:** Collect public datasets from official US sources.
2. **Data Cleaning:** Clean and prepare the datasets for analysis.
3. **Data Integration:** Combine datasets using county FIPS codes.
4. **Data Analysis:** Explore relationships between wealth, crime, and healthcare.
5. **Visualization:** Present findings through charts, maps, and an interactive dashboard.

## Analytical Methods

| Method | Purpose |
|---|---|
| Descriptive Statistics | Understand the data and its distributions |
| Data Visualization | Discover patterns and differences |
| Correlation Analysis | Explore relationships between indicators |
| Hypothesis Testing | Evaluate statistical differences |
| Linear Regression | Study relationships while considering other factors |
| Clustering | Identify groups of similar counties |
| PCA | Explore the main dimensions of socioeconomic data |
| Geospatial Analysis | Visualize geographic patterns |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas & NumPy | Data processing and analysis |
| Matplotlib & Seaborn | Data visualization |
| Plotly | Interactive visualizations |
| SciPy & Statsmodels | Statistical analysis |
| Scikit-learn | Machine learning and clustering |
| GeoPandas | Geographic data analysis |
| Jupyter Notebook | Research and experimentation |
| Streamlit or Power BI | Interactive dashboard |
| Git & GitHub | Version control |

## Repository Structure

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
│   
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
│       │   ├── census.py
│       │   ├── fbi.py
│       │   ├── cdc.py
│       │   └── hrsa.py
│       │
│       ├── validation/
│       │   ├── schemas.py
│       │   └── quality_checks.py
│       │
│       ├── processing/
│       │   ├── cleaning.py
│       │   ├── geography.py
│       │   ├── features.py
│       │   └── integration.py
│       │
│       ├── analysis/
│       │   ├── descriptive.py
│       │   ├── statistical.py
│       │   └── clustering.py
│       │
│       └── visualization/
│           ├── charts.py
│           └── maps.py
│
├── dashboards/
├── reports/
├── tests/
│
├── .env.example
├── .gitignore
├── LICENSE
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Data Quality and Responsible Analysis

The project uses public, aggregated data. Important considerations include:

- Missing crime reports must not be interpreted as zero crime.
- Crime comparisons must account for reporting coverage.
- Statistical estimates may contain uncertainty.
- Healthcare availability does not necessarily represent healthcare quality.
- Correlation does not prove causation.
- County-level results do not describe every individual living in that county.

The goal is to analyze communities responsibly without making unsupported assumptions or stigmatizing populations.

## Project Status

**Current stage:** Project specification and data collection preparation.

Planned milestones:

- [ ] Collect and document Census ACS data.
- [ ] Collect CDC PLACES health indicators.
- [ ] Prepare county FIPS identifiers.
- [ ] Integrate healthcare data from HRSA.
- [ ] Examine FBI crime data and reporting coverage.
- [ ] Build the final analytical dataset.
- [ ] Perform exploratory and statistical analysis.
- [ ] Develop visualizations and dashboard.
- [ ] Complete the final research report.

## Expected Results

The final project will include:

- Documented public datasets.
- A reproducible Python data processing pipeline.
- A cleaned and integrated county-level dataset.
- Exploratory and statistical analysis notebooks.
- Visualizations and an interactive dashboard.
- A final research report explaining the findings and limitations.

## Author

**Anes Touati**

- Portfolio: [anestouati.tech](https://anestouati.tech)
- Email: anes.abdelmounaim.touati@gmail.com

## Disclaimer

This project is developed for educational and research purposes. Its findings describe statistical relationships and geographic patterns. They should not be interpreted as proof of direct causation.