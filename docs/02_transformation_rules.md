# Transformation Rules

## Purpose
Define deterministic cleaning, standardization, and flagging logic for the Online Retail dataset using findings from:
- `docs/01_data_profiling_AI.md`
- `docs/example_data_profiling.md`

## Profiling Facts Used As Inputs
- Rows: 541,909
- Columns: 8
- Exact duplicate rows: 5,268
- Missing `Description`: 1,454
- Missing `CustomerID`: 135,080 (24.93%)
- Cancelled invoices (`InvoiceNo` starts with `C`): 9,288
- Negative `Quantity`: 10,624
- Negative `Quantity` not cancelled: 1,336
- Negative `UnitPrice`: 2
- Zero `UnitPrice`: 2,515
- `Unspecified` country rows: 446
- Malformed `Description` (numeric value): 1 known row

---

## Scope
- Input columns: `InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`
- Output target: curated transaction dataset with standardized types and explicit quality/anomaly flags

---

## Global Rules

| Rule ID | Rule | Transformation |
|---|---|---|
| GR-01 | Preserve raw dataset | Do not alter/drop raw source rows in place; write to curated output |
| GR-02 | Normalize null representations | Convert empty strings and whitespace-only text to `NULL` |
| GR-03 | Trim text fields | Apply trim to `InvoiceNo`, `StockCode`, `Description`, `Country` |
| GR-04 | Keep anomalous business rows | Keep cancellations, returns, operational codes, zero/negative prices; classify with flags |
| GR-05 | Deterministic duplicate handling | Create `is_exact_duplicate`; curated dedup view may keep first exact occurrence |

---

## Column-Level Rules

## 1) `InvoiceNo`

| Rule ID | Condition | Transformation |
|---|---|---|
| INV-01 | Any row | Cast to string and trim |
| INV-02 | `InvoiceNo` matches `^C` (case-insensitive) | `is_cancelled_invoice = 1`, else `0` |
| INV-03 | Repeated `InvoiceNo` values | Keep all rows (invoice can contain multiple lines) |

## 2) `StockCode`

| Rule ID | Condition | Transformation |
|---|---|---|
| STK-01 | Any row | Cast to string, trim, uppercase |
| STK-02 | `StockCode` in (`POST`, `DOT`, `M`, `AMAZONFEE`, `BANK CHARGES`, `CRUK`, `B`) | `is_operational_code = 1`, else `0` |
| STK-03 | Same `StockCode` mapped to multiple descriptions | Keep all values; do not force one-to-one mapping |

## 3) `Description`

| Rule ID | Condition | Transformation |
|---|---|---|
| DSC-01 | Non-null value | Cast to string, trim, uppercase into `description_clean` |
| DSC-02 | Null value | Keep `description_clean = NULL`; set `is_missing_description = 1` |
| DSC-03 | Raw value is non-string numeric (malformed) | Set `is_malformed_description = 1`; set `description_clean = NULL` |
| DSC-04 | Otherwise | `is_missing_description = 0`, `is_malformed_description = 0` |

## 4) `Quantity`

| Rule ID | Condition | Transformation |
|---|---|---|
| QTY-01 | Any row | Cast to integer |
| QTY-02 | `Quantity < 0` and `is_cancelled_invoice = 1` | Keep; classify as cancellation/return movement |
| QTY-03 | `Quantity < 0` and `is_cancelled_invoice = 0` | Keep; set `is_negative_non_cancelled_qty = 1` |
| QTY-04 | Any row | Create `abs_quantity = ABS(Quantity)` |

## 5) `InvoiceDate`

| Rule ID | Condition | Transformation |
|---|---|---|
| DAT-01 | Any row | Parse/ensure datetime |
| DAT-02 | Any row | Derive `invoice_date` (date), `invoice_year`, `invoice_month`, `invoice_day` |

## 6) `UnitPrice`

| Rule ID | Condition | Transformation |
|---|---|---|
| PRC-01 | Any row | Cast to decimal/float |
| PRC-02 | `UnitPrice = 0` | Set `is_zero_price = 1`, else `0` |
| PRC-03 | `UnitPrice < 0` | Set `is_negative_price = 1`, else `0` |

## 7) `CustomerID`

| Rule ID | Condition | Transformation |
|---|---|---|
| CUS-01 | Any row | Cast to nullable ID format (remove float artifact, e.g., `17850.0 -> 17850`) |
| CUS-02 | `CustomerID IS NULL` | Set `is_missing_customer = 1`, else `0` |

## 8) `Country`

| Rule ID | Condition | Transformation |
|---|---|---|
| CTR-01 | Any row | Cast to string, trim, uppercase |
| CTR-02 | Value typo variant (e.g., `UNSPECEFIED`) | Standardize to `UNSPECIFIED` |
| CTR-03 | `Country = 'UNSPECIFIED'` | Set `is_country_unspecified = 1`, else `0` |

---

## Derived Fields

| Rule ID | Formula | Purpose |
|---|---|---|
| MET-01 | `line_revenue = Quantity * UnitPrice` | Signed net effect including returns/cancellations |
| MET-02 | `gross_revenue = abs_quantity * UnitPrice` | Volume/value measure independent of quantity sign |
| MET-03 | `is_anomalous_financial_row = 1` if (`Quantity < 0 AND is_cancelled_invoice = 0`) OR (`UnitPrice < 0`) | Consolidated anomaly review flag |

---

## Duplicate Policy

| Rule ID | Condition | Transformation |
|---|---|---|
| DUP-01 | Exact duplicate across all source columns | Set `is_exact_duplicate = 1` for all members in duplicate group |
| DUP-02 | Curated deduplicated view required | Keep deterministic first row per exact duplicate key; expose duplicate count metadata |

---

## Post-Transformation Validation Checks

| Check ID | Validation |
|---|---|
| VAL-01 | `InvoiceNo`, `StockCode`, and `Country` are trimmed |
| VAL-02 | `StockCode`, `description_clean`, and `Country` are uppercase when non-null |
| VAL-03 | `is_cancelled_invoice = 1` iff `InvoiceNo` starts with `C` |
| VAL-04 | All null `CustomerID` rows have `is_missing_customer = 1` |
| VAL-05 | All `UnitPrice = 0` rows have `is_zero_price = 1` |
| VAL-06 | All `UnitPrice < 0` rows have `is_negative_price = 1` |
| VAL-07 | All `Quantity < 0` and non-cancelled rows have `is_negative_non_cancelled_qty = 1` |
| VAL-08 | All exact duplicate rows are flagged |
| VAL-09 | Malformed description rows are flagged and nulled in `description_clean` |

---

## Implementation Order
1. Type normalization (`InvoiceDate`, numeric fields, IDs, text casting).
2. Text normalization (trim, case standardization, typo harmonization).
3. Flag generation (cancellation, operational, missingness, anomaly, duplicates).
4. Derived metric computation (`abs_quantity`, revenue fields).
5. Validation checks and quality report output.
