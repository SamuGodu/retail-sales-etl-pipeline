# Data Profiling Report

## Dataset Information

- Dataset: Online Retail
- Source: UCI Machine Learning Repository
- File Type: Excel (.xlsx)

---

# Dataset Shape

| Metric | Value |
|---|---|
| Rows | 541,909 |
| Columns | 8 |

---

# Column Overview

| Column | Data Type | Description |
|---|---|---|
| InvoiceNo | object | Transaction identifier |
| StockCode | object | Product identifier |
| Description | object | Product description |
| Quantity | int64 | Quantity purchased |
| InvoiceDate | datetime64 | Transaction timestamp |
| UnitPrice | float64 | Product unit price |
| CustomerID | float64 | Customer identifier |
| Country | object | Customer country |

---

# Missing Values Analysis

| Column | Missing Count |
|---|---|
| Description | 1,454 |
| CustomerID | 135,080 |

## Observations
- CustomerID contains a significant amount of missing data.
- Description contains a smaller amount of missing values.

---

# Duplicate Analysis

- X duplicated rows identified.

## Observations
- Need to determine whether duplicates are true duplicates or repeated transactional events.

---

# Data Type Analysis

## Observations

- CustomerID is stored as float64 due to missing values.
- InvoiceDate was successfully parsed as datetime.
- InvoiceNo remains as object/string, which is appropriate.

---

# Numerical Analysis

## Quantity
- Negative quantities exist.
- Maximum quantity appears unusually large.

## UnitPrice
- Negative prices detected.
- Possible data corruption or adjustment records.

---

# Categorical Analysis

## Country
- 38 unique countries identified.

## Observations
- United Kingdom appears to dominate the dataset with 361878 customer counts
- Hong Kong contains 0 customer counts
- 446 rows with unspecified country

---

# Anomalies & Suspicious Data

| Issue | Description |
|---|---|
| Negative Quantity | Possible returns/cancellations |
| Negative UnitPrice | Requires investigation |
| Missing CustomerID | Possible guest transactions |
| Duplicate Rows | Requires validation |

---

# Initial Business Assumptions

- Negative quantities likely represent product returns.
- InvoiceNo may repeat because invoices contain multiple line items.
- Missing CustomerID may represent anonymous customers.

---

# Proposed Transformation Considerations

| Issue | Proposed Action |
|---|---|
| Duplicate Rows | Remove fully duplicated rows |
| Column Names | Standardize to lowercase with underscores |
| InvoiceDate | Preserve datetime format |
| Negative Quantity | Retain for now |
| Missing CustomerID | Retain pending further analysis |

---

# Open Questions

- Are negative UnitPrice values legitimate?
- Should rows with missing Description be retained?
- Are all duplicate rows exact duplicates?

-----------------------------------------------

# Description column anomalies

- Contains 1 row with an 'int' datatype (index 420391)
- Contains 1453 rows with a 'float' datatype
- Mixed datatypes in rows (Contains NAN which is considered as a float)

## Schema Anomaly Detected

A row was identified where the Description column contains an integer value instead of text.

- Description == 20713

Associated characteristics:
- InvoiceNo: 572891
- Quantity: -400
- UnitPrice: 0
- CustomerID missing

This appears to be a malformed or non-standard transactional record and requires special handling during transformation.

- StockCode 20713 is refering to the "Jumbo Bag Owls"

Is the number in the description the correct stock code?

