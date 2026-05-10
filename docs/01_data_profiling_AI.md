# AI Data Profiling Report

## Dataset Information

- Dataset: Online Retail
- Source file: `data/raw/Online Retail.xlsx`
- File type: Excel (`.xlsx`)
- Profile basis: Raw data snapshot loaded directly from source file

---

## Dataset Shape

| Metric | Value |
|---|---:|
| Rows | 541,909 |
| Columns | 8 |
| Exact duplicate rows | 5,268 |

---

## Schema Overview

| Column | Inferred Type | Notes |
|---|---|---|
| InvoiceNo | object | Transaction/invoice identifier |
| StockCode | object | Product or operational code |
| Description | object | Product description; mixed underlying values |
| Quantity | int64 | Signed quantity (sales and returns/cancellations) |
| InvoiceDate | datetime64[us] | Transaction timestamp |
| UnitPrice | float64 | Per-line unit price |
| CustomerID | float64 | Customer identifier with missing values |
| Country | string/object | Customer country |

---

## Date Coverage

| Metric | Value |
|---|---|
| Earliest `InvoiceDate` | 2010-12-01 08:26:00 |
| Latest `InvoiceDate` | 2011-12-09 12:50:00 |

---

## Missing Values

| Column | Missing Count | Missing % |
|---|---:|---:|
| Description | 1,454 | 0.27% |
| CustomerID | 135,080 | 24.93% |
| All other columns | 0 | 0.00% |

Key observations:
- Missing `CustomerID` is the dominant completeness issue.
- `Description` has a small missing fraction and is generally populated.

---

## Column Profiling Highlights

## `InvoiceNo`

- Unique values: 25,900
- Rows starting with `C` (cancellation invoices): 9,288
- Cancelled invoices with positive quantity: 0

Interpretation:
- `InvoiceNo` is not a row-level primary key because one invoice can span many line items.
- Prefix `C` is a reliable cancellation signal.

## `StockCode`

- Unique values: 4,070
- Numeric-like values: 487,036
- Non-numeric-like values: 54,873
- Stock codes mapped to more than one `Description`: 650

Operational/service code frequencies (selected):
- `POST`: 1,256
- `DOT`: 710
- `M`: 572
- `BANK CHARGES`: 37
- `AMAZONFEE`: 34
- `CRUK`: 16
- `B`: 3

Interpretation:
- `StockCode` contains both product identifiers and operational/financial codes.
- One code can map to multiple descriptions, so forced one-to-one mapping is unsafe.

## `Description`

Underlying value types:
- `str`: 540,454
- `float`: 1,454 (these correspond to missing `NaN` values)
- `int`: 1

Detected anomaly row:
- `InvoiceNo`: 572891
- `StockCode`: 23343
- `Description`: 20713
- `Quantity`: -400
- `UnitPrice`: 0.0
- `CustomerID`: missing
- `Country`: United Kingdom

Interpretation:
- The single integer description should be treated as malformed text data.

## `Quantity`

- Negative rows: 10,624
- Zero rows: 0
- Non-cancelled rows with negative quantity: 1,336
- Min: -80,995
- Max: 80,995

Interpretation:
- Most negatives align with cancellations/returns, but a non-trivial subset is not flagged by `InvoiceNo` prefix and should be reviewed.

## `UnitPrice`

- Negative rows: 2
- Zero-price rows: 2,515
- Min: -11,062.06
- Max: 38,970.00

Interpretation:
- Negative and zero prices indicate adjustments, exceptions, or non-standard transactions.

## `CustomerID`

- Unique non-null customers: 4,372
- Missing rows: 135,080
- Customers appearing in multiple countries: 8

Top countries among missing `CustomerID` rows:
- United Kingdom: 133,600
- EIRE: 711
- Hong Kong: 288
- Unspecified: 202
- Switzerland: 125

Interpretation:
- Missing customer linkage is concentrated in a few countries and likely includes operational activity.

## `Country`

- Unique countries: 38
- `Unspecified` rows: 446

Top countries by row count:
- United Kingdom: 495,478
- Germany: 9,495
- France: 8,557
- EIRE: 8,196
- Spain: 2,533

Interpretation:
- The dataset is highly UK-dominant.

---

## Revenue Signal Checks (Line-Level)

Using `line_revenue = Quantity * UnitPrice`:

| Metric | Value |
|---|---:|
| Rows with negative line revenue | 9,290 |
| Rows with zero line revenue | 2,515 |
| Min line revenue | -168,469.60 |
| Max line revenue | 168,469.60 |

Interpretation:
- Signed revenue captures both sales and reversals/adjustments.

---

## Duplicate Analysis

- Exact duplicate rows: 5,268
- Rows participating in duplicate groups (including first occurrences): 10,147
- Distinct duplicate row patterns: 4,837

Interpretation:
- Duplicates are present and should be evaluated with business rules before removal.

---

## Key Data Quality Findings

1. High missingness in `CustomerID` (24.93%).
2. Cancellations are clearly marked via `InvoiceNo` prefix `C`, but 1,336 negative-quantity rows are not.
3. `StockCode` mixes product and operational/financial codes.
4. `Description` contains one malformed integer entry.
5. Zero/negative `UnitPrice` rows exist and require explicit handling.
6. Exact duplicate rows are present at material scale.

---

## Recommended Next Steps

1. Create deterministic flags: `is_cancelled_invoice`, `is_operational_code`, `is_missing_customer`, `is_negative_non_cancelled_qty`, `is_zero_price`.
2. Standardize text fields (`InvoiceNo`, `StockCode`, `Description`, `Country`) with trim/uppercase rules.
3. Keep anomalous rows but classify them for downstream filtering instead of hard deletion.
4. Apply duplicate handling policy after business validation (drop exact duplicates only if confirmed non-semantic).
5. Preserve both signed and absolute quantity/revenue metrics for analysis.
