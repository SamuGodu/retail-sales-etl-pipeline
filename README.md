# Sales Data Pipeline

This repository contains a notebook-based Data Engineering project focused on profiling, cleaning, validating, and transforming a real-world retail transactional dataset using Pandas.

The project simulates a simplified ETL-style workflow where raw retail data is processed into curated analytical datasets while preserving business anomalies, operational records, and data quality visibility.

The dataset used is the UCI Online Retail dataset provided as an Excel source file.

---

# Project Objectives

The main objectives of this project are:

* perform exploratory data profiling
* identify data quality issues
* implement reusable transformation logic
* build a modular transformation pipeline
* preserve raw business information
* generate curated analytical outputs
* validate transformation consistency
* simulate real-world Data Engineering workflows

---

# What You Will Practice

* loading and inspecting raw datasets
* exploratory data profiling
* data quality assessment
* normalization and transformation pipelines
* handling missing values and malformed records
* duplicate detection and deduplication logic
* business-rule flag creation
* operational/service transaction classification
* datetime parsing and feature derivation
* reusable transformation architecture
* modular ETL project structure
* validation and reconciliation checks
* exporting curated analytical datasets

---

# Scenario

You are working with a retail transactional dataset containing ecommerce invoice activity.

The dataset includes:

* invoices
* products
* quantities
* pricing
* customer identifiers
* countries
* timestamps
* operational/service transactions

The dataset contains realistic business and data-quality challenges such as:

* missing customer IDs
* duplicate records
* cancelled invoices
* negative quantities
* negative pricing
* operational/non-product records
* malformed descriptions
* inconsistent country naming
* mixed datatypes
* shipping and manual adjustment transactions

The goal of the project is not simply to clean the data, but to:

* preserve business truth
* classify anomalies
* generate curated analytical outputs
* maintain data lineage
* validate transformation consistency

---

# Dataset Information

Source dataset:

* Online Retail Dataset
* UCI Machine Learning Repository
* File format: Excel (.xlsx)

Dataset shape:

* Rows: 541,909
* Columns: 8

Original columns:

* InvoiceNo
* StockCode
* Description
* Quantity
* InvoiceDate
* UnitPrice
* CustomerID
* Country

---

# Key Profiling Findings

Key findings identified during profiling:

* 135,080 missing CustomerID values
* 10,624 negative quantity rows
* 1,336 negative quantity rows not associated with cancelled invoices
* 2 negative UnitPrice rows
* 2,515 zero-price rows
* 11,363 rows participating in exact duplicate groups
* malformed Description rows
* inconsistent country naming
* operational/service transaction codes:

  * POST
  * DOT
  * M
  * AMAZONFEE
  * BANK CHARGES
  * CRUK
  * B

Operational/service code frequencies:

| Code         | Count |
| ------------ | ----- |
| POST         | 1,256 |
| DOT          | 710   |
| M            | 572   |
| BANK CHARGES | 37    |
| AMAZONFEE    | 34    |
| CRUK         | 16    |
| B            | 3     |

---

# Transformation Pipeline

The transformation pipeline performs:

* global normalization
* text standardization
* datatype enforcement
* duplicate detection
* operational code classification
* anomaly flagging
* missing value handling
* datetime feature engineering
* revenue metric derivation
* validation checks

The pipeline is implemented in:

```text
src/transform.py
```

Key transformation outputs include:

* `is_cancelled_invoice`
* `is_operational_code`
* `is_negative_non_cancelled_qty`
* `is_zero_price`
* `is_negative_price`
* `is_missing_customer`
* `is_country_unspecified`
* `is_exact_duplicate`
* `is_anomalous_financial_row`
* `line_revenue`
* `gross_revenue`

---

# Validation Layer

The project includes post-transformation validation checks to verify:

* text normalization consistency
* duplicate detection correctness
* flag consistency
* cancellation logic
* malformed description handling
* anomaly classification accuracy

Validation checks are executed automatically during pipeline execution.

---

# Project Structure

```text
README.md
requirements.txt
.gitignore

data/
  raw/
    Online Retail.xlsx
  processed/
    online_retail_curated.csv
    online_retail_deduplicated.csv
    data_quality_summary.csv

docs/
  01_data_profiling_AI.md
  02_transformation_rules.md
  transformation_checklist.md

notebooks/
  01_data_profiling.ipynb
  02_data_transform.ipynb

src/
  __init__.py
  transform.py
  load.py
```

---

# Setup

Clone the repository and move into the project folder:

```bash
git clone <your-repo-url>
cd sales-data-pipeline

python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows PowerShell
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

---

# How To Work Through The Project

Open the full project folder in Visual Studio Code and work through the notebooks in this order:

1. `notebooks/01_data_profiling.ipynb`
2. `notebooks/02_data_transform.ipynb`

Use this workflow as you go:

1. Load and inspect the raw dataset.
2. Perform exploratory data profiling and identify quality issues.
3. Document profiling findings and transformation rules.
4. Implement transformation logic inside `src/transform.py`.
5. Re-run notebook cells after each transformation update.
6. Validate transformation outputs against profiling expectations.
7. Generate curated datasets and quality summary outputs.

---

# Running The Pipeline

Run the transformation pipeline from the notebook:

```python
from src.transform import transform_data

df_curated = transform_data(df_raw.copy())
```

Generate output artifacts:

```python
from src.load import save_all_outputs
from src.transform import SOURCE_COLUMNS

save_all_outputs(
    df_curated,
    "../data/processed",
    SOURCE_COLUMNS
)
```

---

# Output Artifacts

The pipeline generates the following outputs:

| Output                           | Description                                                    |
| -------------------------------- | -------------------------------------------------------------- |
| `online_retail_curated.csv`      | Full curated dataset with all rows, flags, and derived metrics |
| `online_retail_deduplicated.csv` | Deduplicated analytical dataset                                |
| `data_quality_summary.csv`       | Summary table containing data quality metrics and flag counts  |

---

# Main Technologies Used

* Python
* Pandas
* Jupyter Notebook
* VS Code

---

# Learning Objectives

This project focuses on developing practical Data Engineering skills including:

* modular ETL design
* transformation architecture
* analytical data validation
* pipeline orchestration
* business-rule implementation
* data quality auditing
* reproducible project structure

---

# Submitting Your Work

When you finish:

1. Ensure notebooks run from top to bottom without errors.
2. Verify validation checks return expected results.
3. Confirm output artifacts are generated successfully.
4. Commit your changes.
5. Push the repository to GitHub.

Example:

```bash
git add .
git commit -m "Complete sales data pipeline project"
git push
```

---

# Done Checklist

You are done when:

* all profiling tasks are completed
* all transformation rules are implemented
* validations return expected results
* output artifacts are generated successfully
* notebooks run from top to bottom
* work is committed and pushed to GitHub

---

# Troubleshooting

If notebook imports fail:

* ensure the project root folder is opened in VS Code
* confirm the notebook kernel uses the project virtual environment
* restart the kernel after modifying files inside `src/`

If notebooks still use old transformation logic:

```python
import importlib
import src.transform

importlib.reload(src.transform)
```

If processed outputs are missing:

* verify the `data/processed/` directory exists
* rerun the export step from the notebook
