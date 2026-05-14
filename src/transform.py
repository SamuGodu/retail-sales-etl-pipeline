# src/transform.py

# ==================================================
# Imports
# ==================================================

import pandas as pd

# ==================================================
# Constants / Configuration
# ==================================================

TEXT_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Country"
]

SOURCE_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]

OPERATIONAL_CODES = {
    "POST",
    "DOT",
    "M",
    "AMAZONFEE",
    "BANK CHARGES",
    "CRUK",
    "B"
}

COUNTRY_STANDARDIZATION = {
    "UNSPECEFIED": "UNSPECIFIED"
}


# ==================================================
# Global Normalization Functions
# ==================================================

def normalize_empty_values(df):
    
    text_cols = ["InvoiceNo", "StockCode", "Description", "Country"]
    df[text_cols] = df[text_cols].replace(r"^\s*$", None, regex=True)
    pass


def normalize_text_columns(df):
    
    columns = ['InvoiceNo', 'StockCode', 'Description', 'Country']

    for col in columns:
        df[col] = df[col].str.strip()
    pass


# ==================================================
# InvoiceNo Transformations
# ==================================================

def transform_invoice_no(df):

    df['InvoiceNo'] = df['InvoiceNo'].astype(str)
    
    df['is_cancelled_invoice'] = df['InvoiceNo'].str.upper().str.startswith('C').astype(int)
    pass


# ==================================================
# StockCode Transformations
# ==================================================

def transform_stock_code(df):

    df['StockCode'] = df['StockCode'].astype(str)
    
    df['StockCode'] = df['StockCode'].str.strip().str.upper()
    operational_code = ['POST', 'DOT', 'M', 'AMAZONFEE', 'BANK CHARGES', 'CRUK', 'B']
    
    df['is_operational_code'] = (
        df['StockCode']
        .isin(operational_code)
        .astype(int)
    )
    pass


# ==================================================
# Description Transformations
# ==================================================

def transform_description(df):

    valid_text = (
        df["Description"].notna()
        & df["Description"].apply(lambda x: isinstance(x, str))
        & (df["Description"].str.strip() != "")
    )

    df['description_clean'] = df['Description'].where(valid_text,"NULL")

    df['Description'] = df['Description'].str.strip().str.upper()

    df['is_missing_description'] = df['Description'].isna()

    df['is_malformed_description'] = (
    df['Description'].notna()
    & df['Description'].apply(lambda x: not isinstance(x,str)))

    df.loc[df['is_malformed_description'], 'description_clean'] = pd.NA
    pass


# ==================================================
# Quantity Transformations
# ==================================================

def transform_quantity(df):

    df['Quantity'] = df['Quantity'].astype(int)

    negative_non_cancelled = (
        (df['Quantity'] < 0)
        & (df['is_cancelled_invoice'] == 0)
    )

    df['is_negative_non_cancelled_qty'] = negative_non_cancelled

    df['abs_quantity'] = df['Quantity'].abs()
    pass


# ==================================================
# InvoiceDate Transformations
# ==================================================

def transform_invoice_date(df):

    pd.to_datetime(df['InvoiceDate'])

    df['invoice_date'] = df['InvoiceDate'].dt.date

    df['invoice_year'] = df['InvoiceDate'].dt.year

    df['invoice_month'] = df['InvoiceDate'].dt.month

    df['invoice_day'] = df['InvoiceDate'].dt.day
    pass


# ==================================================
# UnitPrice Transformations
# ==================================================

def transform_unit_price(df):

    df['UnitPrice'] = pd.to_numeric(df['UnitPrice'], errors="coerce")

    df['is_zero_price'] = df['UnitPrice'] == 0

    df['is_negative_price'] = df['UnitPrice'] < 0
    pass


# ==================================================
# CustomerID Transformations
# ==================================================

def transform_customer_id(df):

    df['CustomerID'] = df['CustomerID'].astype('Int64')

    df['is_missing_customer'] = df['CustomerID'].isna()
    pass


# ==================================================
# Country Transformations
# ==================================================

def transform_country(df):

    df['Country'] = df['Country'].astype(str)

    df['Country'] = df['Country'].str.strip().str.upper()

    country_map = {
        "UNSPECEFIED": "UNSPECIFIED",
        "UNSPECIFED": "UNSPECIFIED",
    }


    df["Country"] = df["Country"].replace(country_map)

    df['is_country_unspecified'] = df['Country'] == 'UNSPECIFIED'
    pass


# ==================================================
# Duplicate Handling
# ==================================================

def flag_duplicates(df):
    source_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "CustomerID",
        "Country"
    ]

    df['is_exact_duplicate'] = df.duplicated(
        subset=source_columns,
        keep=False
    )

    df[df["is_exact_duplicate"]].sort_values(source_columns)

    df_deduplicated = df.drop_duplicates(
        subset=source_columns,
        keep="first"
    )
    pass


# ==================================================
# Derived Metrics
# ==================================================

def create_derived_metrics(df):

    df['line_revenue'] = df['Quantity'] * df['UnitPrice']

    df['gorss_revenue'] = df['abs_quantity'] * df['UnitPrice']

    valid_text = (
        df["Description"].notna()
        & df["Description"].apply(lambda x: isinstance(x, str))
        & (df["Description"].str.strip() != "")
    )

    df['description_clean'] = df['Description'].where(valid_text,"NULL")

    anomalous_financial = (
        ((df['Quantity'] < 0)
        & (df['is_cancelled_invoice'] == 0))
        | (df['UnitPrice'] < 0)
    )

    df['is_anomalous_financial_row'] = anomalous_financial
    pass


# ==================================================
# Validation Functions
# ==================================================

def validate_transformations(df):

    # 1) InvoiceNo, StockCode, Country are trimmed
    bad_trim = (
        (df["InvoiceNo"].notna() & (df["InvoiceNo"] != df["InvoiceNo"].str.strip())) |
        (df["StockCode"].notna() & (df["StockCode"] != df["StockCode"].str.strip())) |
        (df["Country"].notna() & (df["Country"] != df["Country"].str.strip()))
    )
    print("1 bad rows:", bad_trim.sum())

    # 2) StockCode, description_clean, Country uppercase where non-null
    bad_upper = (
        (df["StockCode"].notna() & (df["StockCode"] != df["StockCode"].str.upper())) |
        (df["description_clean"].notna() & (df["description_clean"] != df["description_clean"].str.upper())) |
        (df["Country"].notna() & (df["Country"] != df["Country"].str.upper()))
    )
    print("2 bad rows:", bad_upper.sum())

    # 3) is_cancelled_invoice = 1 iff InvoiceNo starts with C
    starts_c = df["InvoiceNo"].fillna("").str.startswith("C")
    bad_cancel_flag = (
        (starts_c & (df["is_cancelled_invoice"] != 1)) |
        (~starts_c & (df["is_cancelled_invoice"] != 0))
    )
    print("3 bad rows:", bad_cancel_flag.sum())

    # 4) CustomerID null -> is_missing_customer = 1
    bad_missing_customer = df["CustomerID"].isna() & (df["is_missing_customer"] != 1)
    print("4 bad rows:", bad_missing_customer.sum())

    # 5) UnitPrice == 0 -> is_zero_price = 1
    bad_zero_price = (df["UnitPrice"] == 0) & (df["is_zero_price"] != 1)
    print("5 bad rows:", bad_zero_price.sum())

    # 7) Quantity < 0 and not cancelled -> is_negative_non_cancelled_qty = 1
    bad_neg_non_cancelled_qty = (
        (df["Quantity"] < 0) &
        (df["is_cancelled_invoice"] == 0) &
        (df["is_negative_non_cancelled_qty"] != 1)
    )
    print("7 bad rows:", bad_neg_non_cancelled_qty.sum())

    # 8) Malformed descriptions are flagged and description_clean is null
    # assumes flag column is is_malformed_description
    bad_malformed = (df["is_malformed_description"] == 1) & df["description_clean"].notna()
    print("8 bad rows:", bad_malformed.sum())

    # 9) Exact duplicates are flagged
    dup_cols = ["InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate", "UnitPrice", "CustomerID", "Country"]
    is_exact_dup = df.duplicated(subset=dup_cols, keep=False)
    bad_dup_flag = is_exact_dup & (df["is_exact_duplicate"] != 1)
    print("9 bad rows:", bad_dup_flag.sum())
    pass


# ==================================================
# Main Transformation Pipeline
# ==================================================

def transform_data(df):
    """
    Main orchestration function.
    Applies all transformations in order.
    """

    # Step 1
    # Global normalization

    # Step 2
    # Invoice transformations

    # Step 3
    # StockCode transformations

    # Step 4
    # Description transformations

    # Step 5
    # Quantity transformations

    # Step 6
    # InvoiceDate transformations

    # Step 7
    # UnitPrice transformations

    # Step 8
    # CustomerID transformations

    # Step 9
    # Country transformations

    # Step 10
    # Duplicate handling

    # Step 11
    # Derived metrics

    # Step 12
    # Validation

    # Return transformed dataframe

    pass