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

## InvoiceNo

### Observations
- 25900 unique values
- Canceled invoices suspects (Starts with "C")
    - 9288 rows
- Not only cancelled Invoices contain negative values quantities

### Conclusions
We have duplicate values which could mean that theirs InvoiceID's used in multiple orders. 


## Quantity

### Observations
- 10624 records with quantity < 0
- 1336 records with negative values and not from cancelled invoices
- NO 0 values
- MAX = 80995
- MIN = -80995


### Conclusions
Theres Not cancelled invoiceID's with negative quantities. Theres multiple quantitie's which postivive/nergative value match as well as the description. Need to identify if the negative values not coming from a cancelled invoice are correct.

## CustomerID

### Observations
- 135080 missing customer values equivalent to 24.826%
- 4372 Unique values
- float64 type
- 202 rows where both CustomerID is missing and Country = "Unspecified"

### Conclusion
Invoices are either fully associated with a CustomerID or entirely missing CustomerID values. Missing customer linkage is likely associated with:
  - operational transactions
  - inventory adjustments
  - non-customer activity
  - cancellation-related records


## StockCode

### Observations
- 4070 unique values
- two different datatpyes
    - 487036 int type
    - 54873 str type
- 650 StockCodes with multiple descriptions
- Contains operational codes, service changes, manual adjustments, shipping fees
    - POST | shipping/postage
    - DOT | dotcom postage / online fees
    - M | manual adjustment
- Negative revenue analysis revealed several StockCodes associated with operational or financial activity rather than standard product sales.
    Notable examples include:
    - AMAZONFEE
    - M (Manual)
    - BANK CHARGES
    - CRUK
    - B

### Conclusions
StockCode contain two different datatype, this could be due to the reason that the data also contains transactions/operational codes/financial activity. Theirs also multiple StockCodes that contain more than one product description.

## Description

### Observations
- 1454 missing values
- 4223 unique values
- three different datatypes
    - 540454 str type
    - 1454 float type
    - 1 int type
- 1123 records with operational event categories
- Correct recorgs with uppercase descriptions aside from units/dimension/punctuation

## Country

### Observations
- 38 unique values
- 1 value = 'Unspecified'
    - 446 records with 'Unspecefied' Country
- Multiple customers with more than 1 country
- United Kindgdom country with most Operational code usage
- Hong Kong country with 100% missing customer ID
- United Kingdom most revenue and cancellations


### Conclusions
Multiple records with 'Unspecified' value, no missing Values. From previous investigation, it wont be easy to aquire the country using customerID. Records don't require to be removed.


## UnitPrice

### Observations
- 1630 unique values
- 2 negative values
- 2515 records with 0 unitprice
- 9288 records with negative quantities and positive UnitPrice

### Conclusions