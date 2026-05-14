from pathlib import Path
from datetime import datetime
import pandas as pd


def ensure_output_dir(output_dir):
    Path(output_dir).mkdir(parents=True, exist_ok=True)


def save_curated_dataset(df, output_path):
    df.to_csv(output_path, index=False)


def save_deduplicated_dataset(df, output_path, source_columns):
    df_deduplicated = df.drop_duplicates(
        subset=source_columns,
        keep="first"
    )

    df_deduplicated.to_csv(output_path, index=False)


def create_quality_summary(df):
    flag_columns = [
        "is_cancelled_invoice",
        "is_operational_code",
        "is_missing_description",
        "is_malformed_description",
        "is_negative_non_cancelled_qty",
        "is_zero_price",
        "is_negative_price",
        "is_missing_customer",
        "is_country_unspecified",
        "is_exact_duplicate",
        "is_anomalous_financial_row",
    ]

    summary = []

    for col in flag_columns:
        summary.append({
            "metric": col,
            "true_count": int(df[col].sum()),
            "false_count": int(len(df) - df[col].sum()),
            "total_rows": int(len(df)),
        })

    return pd.DataFrame(summary)


def create_run_metadata(source_file):
    return pd.DataFrame([
        {
            "source_file": source_file,
            "run_timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    ])


def save_quality_summary(summary_df, output_path):
    summary_df.to_csv(output_path, index=False)


def save_run_metadata(metadata_df, output_path):
    metadata_df.to_csv(output_path, index=False)


def save_all_outputs(df, output_dir, source_columns, source_file):
    ensure_output_dir(output_dir)

    output_dir = Path(output_dir)

    save_curated_dataset(
        df,
        output_dir / "online_retail_curated.csv"
    )

    save_deduplicated_dataset(
        df,
        output_dir / "online_retail_deduplicated.csv",
        source_columns
    )

    quality_summary = create_quality_summary(df)

    save_quality_summary(
        quality_summary,
        output_dir / "data_quality_summary.csv"
    )

    metadata = create_run_metadata(source_file)

    save_run_metadata(
        metadata,
        output_dir / "run_metadata.csv"
    )