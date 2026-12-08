# Data-Analytics-banking-and-finance


## 📊 Project Overview

The **Central Bank Monetary Policy & Inflation Analytics Platform** is an end-to-end data analytics solution designed to support central banking research, monetary policy monitoring, inflation analysis, economic forecasting, and evidence-based decision-making.

The platform integrates macroeconomic datasets, performs advanced statistical analysis, identifies inflation trends, monitors monetary indicators, and delivers interactive executive dashboards.

Inspired by central banking analytical requirements of institutions such as Nepal Rastra Bank (NRB), Federal Reserve, and European Central Bank.

> 🎯 **Mission:** Build a reliable economic intelligence platform that converts raw macroeconomic data into meaningful insights for monetary policy analysis.

---

## 🖥️ Platform Preview

<p align="center">
  <img src="https://placehold.co/1200x650/0B1F33/FFFFFF?text=CENTRAL+BANK+ECONOMIC+INTELLIGENCE+DASHBOARD" width="100%" alt="Central Bank Analytics Dashboard Placeholder"/>
</p>

*Dashboard preview placeholder — replace with actual Power BI dashboard screenshots.*

### Key Dashboard Components

| Module | Description |
|---|---|
| Executive Overview | Overall macroeconomic performance |
| Inflation Monitor | CPI and inflation trends |
| Monetary Indicators | Money supply and interest rates |
| Economic Trends | GDP and macroeconomic indicators |
| Forecasting Center | Inflation forecasting |
| Policy Intelligence | Scenario and sensitivity analysis |

---

## 🎯 Business Objectives

- Monitor Consumer Price Index (CPI) movements.
- Analyze headline and core inflation.
- Identify food and non-food inflation trends.
- Evaluate money supply growth.
- Analyze policy and market interest rates.
- Study monetary policy transmission.
- Forecast future inflation trends.
- Generate automated economic intelligence reports.
- Support evidence-based monetary policy research.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Official Economic Data Sources] --> B[Data Ingestion]
    B --> C[Python ETL Pipeline]
    C --> D[Data Validation]
    D --> E[(PostgreSQL)]
    E --> F[Advanced SQL Analytics]
    F --> G[Python Statistical Analysis]
    G --> H[Inflation Forecasting]
    F --> I[Power BI Dashboard]
    H --> I
    I --> J[Executive Reports]
    J --> K[Policy Intelligence]
```

---

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Statistics | SciPy, Statsmodels |
| Machine Learning | Scikit-learn |
| Database | PostgreSQL |
| Query Language | Advanced SQL |
| Visualization | Power BI, Plotly |
| Forecasting | ARIMA, SARIMA |
| Data Processing | Python ETL |
| API | FastAPI |
| Infrastructure | Docker |
| Version Control | Git & GitHub |

---

## 📁 Repository Structure

```text
central-bank-inflation-analytics/
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── external/
│   └── synthetic/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_inflation_analysis.ipynb
│   ├── 04_monetary_analysis.ipynb
│   └── 05_inflation_forecasting.ipynb
│
├── src/
│   ├── ingestion/
│   ├── preprocessing/
│   ├── validation/
│   ├── analytics/
│   ├── forecasting/
│   └── reporting/
│
├── sql/
│   ├── schema.sql
│   ├── transformations.sql
│   ├── inflation_analysis.sql
│   └── economic_kpis.sql
│
├── dashboard/
│   ├── powerbi/
│   └── screenshots/
│
├── api/
│   ├── main.py
│   └── routes/
│
├── tests/
│   ├── test_ingestion.py
│   ├── test_validation.py
│   └── test_analytics.py
│
├── reports/
│   ├── monthly/
│   └── quarterly/
│
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.md
│   └── methodology.md
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 📈 Core Analytical Modules

### 1. Inflation Analytics

- Consumer Price Index (CPI)
- Headline Inflation
- Core Inflation
- Food Inflation
- Non-Food Inflation
- Monthly Inflation
- Year-over-Year Inflation
- Regional Inflation Analysis

### 2. Monetary Analytics

- Broad Money Supply (M2)
- Narrow Money Supply (M1)
- Credit Growth
- Deposit Growth
- Policy Interest Rate
- Weighted Average Lending Rate
- Weighted Average Deposit Rate

### 3. Economic Intelligence

- GDP Growth Analysis
- Inflation-Money Supply Relationship
- Interest Rate Sensitivity
- Correlation Analysis
- Time-Series Analysis
- Macroeconomic Trend Monitoring

### 4. Inflation Forecasting

- Historical Trend Analysis
- Stationarity Testing
- ADF Test
- ACF / PACF Analysis
- ARIMA Modeling
- SARIMA Modeling
- Forecast Evaluation

### 5. Executive Reporting

- Monthly Economic Report
- Inflation Monitoring Report
- Monetary Indicators Report
- Forecasting Report
- Automated KPI Reporting

---

## 📊 Key Performance Indicators (KPIs)

| KPI | Analytical Purpose |
|---|---|
| Headline Inflation | Overall price movement |
| Core Inflation | Underlying inflation trend |
| Food Inflation | Food price pressure |
| M2 Growth | Broad money expansion |
| Credit Growth | Private sector credit expansion |
| Deposit Growth | Banking deposit trends |
| Policy Rate | Monetary policy stance |
| Forecast Error | Model forecasting performance |

---

## 🗄️ Data Sources

The platform is designed to support:

- [Nepal Rastra Bank](https://www.nrb.org.np/)
- [World Bank Open Data](https://data.worldbank.org/)
- [International Monetary Fund](https://data.imf.org/)
- [Federal Reserve Economic Data](https://fred.stlouisfed.org/)
- [BIS Statistics](https://www.bis.org/statistics/)

**Data Integrity Policy:** Publicly available data and explicitly labeled synthetic datasets will be used. No confidential central bank or commercial bank information is assumed to
