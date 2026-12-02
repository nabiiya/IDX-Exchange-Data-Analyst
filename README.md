# California Real Estate Market Analysis

**IDX Exchange | Data Analyst Internship**

## Project Overview

This project analyzes California residential real estate market trends using Multiple Listing Service (MLS) data from January 2024 through April 2026. The goal is to transform raw real estate data into meaningful insights that support market analysis, pricing decisions, and competitive intelligence.

As a Data Analyst Intern at IDX Exchange, I developed a data processing pipeline using Python and created interactive Tableau dashboards to analyze housing market trends, transaction activity, and real estate agent and brokerage performance.

## Project Objectives

- Analyze residential housing prices and market trends over time.
- Evaluate market activity through new listings, closed sales, and days on market.
- Identify pricing patterns across cities, counties, and ZIP codes.
- Analyze real estate agent and brokerage performance.
- Improve data quality through cleaning, validation, and outlier detection.
- Communicate analytical insights through interactive dashboards.

## Technologies and Tools

| Tool             | Application                                      |
| ---------------- | ------------------------------------------------ |
| Python           | Data processing and analysis                     |
| Pandas           | Data cleaning, transformation, and aggregation   |
| NumPy            | Numerical calculations and data validation       |
| Matplotlib       | Exploratory data visualization                   |
| GeoPandas        | Geospatial analysis and school district matching |
| Tableau          | Interactive dashboards and business intelligence |
| Jupyter Notebook | Exploratory analysis and development             |
| Git and GitHub   | Version control and project documentation        |
| VS Code          | Development environment                          |

## Dataset

The primary dataset consists of California residential MLS listing and transaction records covering January 2024 through April 2026.

The analysis incorporates property characteristics, listing prices, closing prices, transaction dates, geographic information, and real estate agent and brokerage information.

Additional data sources include:

- Federal Reserve Economic Data (FRED) for 30-year mortgage rates.
- California school district boundary data for geographic enrichment.

The original MLS datasets and processed data files are confidential and are not included in this repository.

## Data Processing and Methodology

### Week 1 — Data Aggregation

- Combined monthly MLS listing and sold datasets.
- Filtered records to include residential properties.
- Prepared consolidated datasets for further analysis.

### Weeks 2–3 — Exploratory Data Analysis and Mortgage Rate Enrichment

- Examined data distributions, missing values, and property characteristics.
- Analyzed preliminary housing market and pricing trends.
- Retrieved historical mortgage rates from FRED.
- Integrated monthly mortgage rates with MLS records.

### Weeks 4–5 — Data Cleaning and Validation

- Standardized date fields and numeric data types.
- Evaluated missing values and redundant columns.
- Identified invalid numeric values and inconsistent transaction dates.
- Performed geographic coordinate validation.
- Prepared cleaned datasets for market analysis.

### Week 6 — Feature Engineering and Market Metrics

Developed additional metrics to support real estate market analysis, including:

- Close-to-original-list price ratio
- Price per square foot
- Days on market
- Listing-to-contract duration
- Contract-to-close duration
- Monthly time periods for trend analysis

Performed geospatial matching using property coordinates and school district boundaries to enrich the dataset.

### Week 7 — Outlier Detection

- Applied the interquartile range (IQR) method to closing prices, living area, and days on market.
- Identified extreme values that could affect analytical results.
- Preserved a flagged dataset for reference.
- Created a filtered dataset for subsequent market analysis.

### Week 8 — Tableau Data Preparation

- Prepared monthly housing market summaries.
- Organized data by county, city, ZIP code, and property subtype.
- Calculated pricing, transaction activity, and market performance metrics.
- Prepared datasets for interactive Tableau visualizations.

### Weeks 9–10 — Dashboard Development and Geographic Validation

- Developed interactive market and competitive analysis dashboards in Tableau.
- Standardized ZIP code formatting and identified unmappable locations.
- Created geographic validation flags and a separate mapping field.
- Preserved original transaction records while excluding unmappable locations from geographic visualizations.
- Performed data integrity checks to verify that geographic validation did not alter original transaction records.

## Tableau Dashboards

### California Real Estate | Market Analysis

An interactive dashboard designed to explore residential housing market trends across California.

Key visualizations include:

- Monthly median home prices
- Top 10 most expensive counties
- Average days on market
- Monthly closed sales
- Average close-to-original-list price ratio
- Monthly new listings

The dashboard supports geographic and property subtype filtering for more targeted market analysis.

![Market Analysis Dashboard](images/market_analysis.png)
_Preliminary dashboard preview — final data validation in progress._

### California Real Estate | Competitive Analysis

An interactive dashboard designed to evaluate real estate agent and brokerage performance and geographic market activity.

Key visualizations include:

- Top 100 listing agents by sales volume
- Top 100 listing agents by units sold
- Top 100 listing offices by sales volume
- Top 100 listing offices by units sold
- ZIP code heat map of median closing prices
- ZIP code heat map of homes sold
- Listing agent performance: selling speed versus pricing outcome

The dashboard includes geographic, property subtype, and date filters to support competitive market analysis.

![Competitive Analysis Dashboard](images/competitive_analysis.png)
_Preliminary dashboard preview — final data validation in progress._

## Project Setup

The Python scripts are organized chronologically to reflect the data processing and analysis workflow completed throughout the internship.

Required Python dependencies can be installed using:

```bash
pip install -r requirements.txt
```

Access to authorized MLS datasets and geographic boundary files is required to run the complete analysis. Due to data confidentiality requirements, these files are not included in the repository.

## Skills Demonstrated

- Exploratory data analysis
- Data cleaning and preprocessing
- Data quality assessment and validation
- Feature engineering
- Statistical outlier detection
- Geospatial analysis
- Real estate market analysis
- Business intelligence and dashboard development
- Data visualization and storytelling
- Technical documentation and version control

## Data Confidentiality

This project was developed as part of the IDX Exchange Data Analyst Internship.

All proprietary MLS datasets, processed transaction records, and confidential data outputs are excluded from this public repository. The repository is intended to demonstrate the analytical methodology and technical skills developed throughout the internship.

## Author

**Caitlin Goh**

Data Analyst Intern — IDX Exchange

Information Science | General Business Minor

University of Maryland, College Park
