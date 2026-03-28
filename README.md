# Customer Analytics ETL Pipeline (Medallion Architecture)

An end-to-end Data Engineering pipeline that simulates, cleans, transforms, and loads customer data into a PostgreSQL Data Warehouse using a Star Schema design.

## 🚀 Project Overview
This project demonstrates a full ETL (Extract, Transform, Load) lifecycle. It moves data through three functional layers to ensure high data quality and analytical readiness.

- **Bronze Layer:** Raw data ingestion.
- **Silver Layer:** Cleaned and standardized data.
- **Gold Layer:** Aggregated business-level metrics and Star Schema modeling.

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Pandas, NumPy, SQLAlchemy
* **Database:** PostgreSQL
* **Environment:** Jupyter Notebooks / Python Scripts

## 📂 Pipeline Architecture

### 1. Data Generation (`generate_raw_data.py`)
Generates a synthetic dataset of 1,000 customers with intentional "dirty" data, including missing values in `age`, `city`, and `phone`, and unformatted strings to simulate real-world data challenges.

### 2. Extract (`extract.ipynb`)
Loads the raw CSV data and moves it into the **Bronze** zone without modifications to maintain a "Single Source of Truth."

### 3. Transform (`transform.ipynb`)
* **Data Quality Analysis:** Identifies missing percentages, invalid emails, and outliers.
* **Cleaning:** Imputes missing ages with median values and standardizes text (Title Case for names, Upper Case for cities).
* **Feature Engineering:** * Created `age_group` (Young, Adult, Senior).
    * Segmented customers (Premium, Regular, Low Value) based on `loyalty_score`.
    * Calculated `tenure_years` and city-level aggregations.

### 4. Load (`load.ipynb`)
Final stage where data is modeled into a **Star Schema** for optimized BI reporting:
* **Fact Table:** `fact_customer`
* **Dimension Tables:** `dim_customer`, `dim_date`, and `dim_segment`.
* Data is pushed to PostgreSQL using `sqlalchemy`.

## 📊 Data Schema

## 🏗️ How to Run
1. Clone the repository.
2. Run `python scripts/generate_raw_data.py` to create the dataset.
3. Execute the notebooks in order: `extract.ipynb` -> `transform.ipynb` -> `load.ipynb`.
4. Ensure a PostgreSQL instance is running with the credentials provided in the `load.ipynb` config.