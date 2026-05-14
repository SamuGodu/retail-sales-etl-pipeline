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
    """
    Replace empty strings / whitespace with nulls.
    """
    pass


def normalize_text_columns(df):
    """
    Trim and standardize text columns.
    """
    pass


# ==================================================
# InvoiceNo Transformations
# ==================================================

def transform_invoice_no(df):
    """
    - Cast datatype
    - Create cancellation flags
    - Validate invoice structure
    """
    pass


# ==================================================
# StockCode Transformations
# ==================================================

def transform_stock_code(df):
    """
    - Cast datatype
    - Normalize formatting
    - Flag operational codes
    - Preserve semantic distinctions
    """
    pass


# ==================================================
# Description Transformations
# ==================================================

def transform_description(df):
    """
    - Clean descriptions
    - Handle malformed rows
    - Standardize formatting
    - Create quality flags
    """
    pass


# ==================================================
# Quantity Transformations
# ==================================================

def transform_quantity(df):
    """
    - Enforce numeric datatype
    - Flag negative quantities
    - Create derived quantity metrics
    """
    pass


# ==================================================
# InvoiceDate Transformations
# ==================================================

def transform_invoice_date(df):
    """
    - Parse datetime
    - Create date dimension fields
    """
    pass


# ==================================================
# UnitPrice Transformations
# ==================================================

def transform_unit_price(df):
    """
    - Enforce numeric datatype
    - Flag pricing anomalies
    """
    pass


# ==================================================
# CustomerID Transformations
# ==================================================

def transform_customer_id(df):
    """
    - Standardize customer identifier
    - Create missing value flags
    """
    pass


# ==================================================
# Country Transformations
# ==================================================

def transform_country(df):
    """
    - Normalize country values
    - Handle unspecified countries
    - Standardize formatting
    """
    pass


# ==================================================
# Duplicate Handling
# ==================================================

def flag_duplicates(df):
    """
    - Detect exact duplicates
    - Create duplicate flags
    """
    pass


# ==================================================
# Derived Metrics
# ==================================================

def create_derived_metrics(df):
    """
    - Revenue calculations
    - Financial anomaly flags
    - Additional analytical fields
    """
    pass


# ==================================================
# Validation Functions
# ==================================================

def validate_transformations(df):
    """
    Run post-transformation validation checks.
    """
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