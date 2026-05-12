# Transformation Implementation Checklist

## Purpose
Operational checklist to implement `docs/02_transformation_rules.md` inside `notebooks/02_data_transform.ipynb`.

## Inputs
- Source data: `data/raw/Online Retail.xlsx`
- Rule source: `docs/02_transformation_rules.md`
- Profiling references:
  - `docs/01_data_profiling_AI.md`
  - `docs/example_data_profiling.md`

---

## 1. Load And Baseline

- [x] Load dataset from raw source.
- [x] Confirm row/column shape is `541909 x 8`.
- [x] Create a raw backup dataframe (`df_raw`) and a working copy (`df`).
- [ ] Ensure no transformations are applied to `df_raw`.

---

## 2. Global Normalization

- [x] Convert empty strings and whitespace-only values in text fields to `NULL`.
- [x] Trim whitespace for: `InvoiceNo`, `StockCode`, `Description`, `Country`.
- [ ] Keep all rows, including anomalies and operational records.

---

## 3. Column Transformations

## 3.1 InvoiceNo
- [x] Cast `InvoiceNo` to string.
- [x] Create `is_cancelled_invoice` using prefix rule (`InvoiceNo` starts with `C`, case-insensitive).
- [x] Do not deduplicate by `InvoiceNo` alone.

## 3.2 StockCode
- [x] Cast `StockCode` to string.
- [x] Trim and uppercase `StockCode`.
- [x] Create `is_operational_code` for: `POST`, `DOT`, `M`, `AMAZONFEE`, `BANK CHARGES`, `CRUK`, `B`.
- [x] Do not force one `StockCode` to one `Description`.

## 3.3 Description
- [x] Create `description_clean` from `Description` when value is valid text.
- [x] Apply trim + uppercase on non-null valid text descriptions.
- [x] Create `is_missing_description` flag.
- [x] Create `is_malformed_description` for numeric/non-string raw descriptions.
- [x] Set `description_clean = NULL` for malformed description rows.

## 3.4 Quantity
- [x] Cast `Quantity` to integer.
- [x] Create `is_negative_non_cancelled_qty` where `Quantity < 0` and `is_cancelled_invoice = 0`.
- [x] Create `abs_quantity = ABS(Quantity)`.

## 3.5 InvoiceDate
- [x] Parse and enforce datetime for `InvoiceDate`.
- [ ] Derive: `invoice_date`, `invoice_year`, `invoice_month`, `invoice_day`.

## 3.6 UnitPrice
- [ ] Cast `UnitPrice` to numeric.
- [ ] Create `is_zero_price` where `UnitPrice = 0`.
- [ ] Create `is_negative_price` where `UnitPrice < 0`.

## 3.7 CustomerID
- [ ] Convert `CustomerID` to nullable ID representation (remove `.0` artifact).
- [ ] Create `is_missing_customer` where `CustomerID` is null.

## 3.8 Country
- [ ] Cast `Country` to string.
- [ ] Trim and uppercase `Country`.
- [ ] Standardize typo variants (for example `UNSPECEFIED`) to `UNSPECIFIED`.
- [ ] Create `is_country_unspecified` where country equals `UNSPECIFIED`.

---

## 4. Duplicate Handling

- [ ] Define exact duplicate key as all original source columns.
- [ ] Create `is_exact_duplicate` for all rows in duplicate groups.
- [ ] If a deduplicated curated output is required, keep deterministic first occurrence only.
- [ ] Preserve a full flagged dataset even when deduplicated output is created.

---

## 5. Derived Metrics

- [ ] Create `line_revenue = Quantity * UnitPrice`.
- [ ] Create `gross_revenue = abs_quantity * UnitPrice`.
- [ ] Create `is_anomalous_financial_row` where:
- [ ] `Quantity < 0 AND is_cancelled_invoice = 0`, or
- [ ] `UnitPrice < 0`.

---

## 6. Validation Checks

- [ ] `InvoiceNo`, `StockCode`, `Country` are trimmed.
- [ ] `StockCode`, `description_clean`, `Country` are uppercase where non-null.
- [ ] `is_cancelled_invoice = 1` iff `InvoiceNo` starts with `C`.
- [ ] All null `CustomerID` rows have `is_missing_customer = 1`.
- [ ] All `UnitPrice = 0` rows have `is_zero_price = 1`.
- [ ] All `UnitPrice < 0` rows have `is_negative_price = 1`.
- [ ] All negative non-cancelled quantity rows have `is_negative_non_cancelled_qty = 1`.
- [ ] Malformed description rows are flagged and nulled in `description_clean`.
- [ ] Exact duplicates are flagged.

---

## 7. Output Artifacts

- [ ] Save curated full dataset with flags.
- [ ] Save optional deduplicated curated dataset (if needed).
- [ ] Save data quality summary table with counts per flag.
- [ ] Record transformation run timestamp and source file name.

---

## 8. Recommended Notebook Section Order

- [ ] Section A: Load and snapshot.
- [ ] Section B: Type normalization.
- [ ] Section C: Text normalization.
- [ ] Section D: Flag creation.
- [ ] Section E: Derived metrics.
- [ ] Section F: Validation checks.
- [ ] Section G: Export curated outputs.
