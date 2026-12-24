"""Reusable data-quality, normalization and distribution helpers."""
from __future__ import annotations

import numpy as np
import pandas as pd
from pandas.api.types import is_numeric_dtype


def normalize_amazon_numeric_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with common Amazon-style numeric fields parsed safely."""
    result = df.copy()
    currency_columns = ("actual_price", "discounted_price")
    numeric_columns = ("rating", "rating_count", "discount_percentage")
    for column in currency_columns:
        if column in result.columns:
            cleaned = (
                result[column].astype("string")
                .str.replace("₹", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.replace("%", "", regex=False)
                .str.strip()
            )
            result[column] = pd.to_numeric(cleaned, errors="coerce")
    for column in numeric_columns:
        if column in result.columns:
            cleaned = (
                result[column].astype("string")
                .str.replace(",", "", regex=False)
                .str.replace("%", "", regex=False)
                .str.strip()
            )
            result[column] = pd.to_numeric(cleaned, errors="coerce")
    return result


def build_data_quality_report(df: pd.DataFrame) -> pd.DataFrame:
    """Return dtype, missingness and distinct-value counts for each column."""
    row_count = len(df)
    missing = df.isna().sum()
    return pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "missing_count": missing,
        "missing_percent": (
            (missing / row_count * 100).round(2)
            if row_count
            else pd.Series(0.0, index=df.columns)
        ),
        "unique_values": df.nunique(dropna=True),
    })


def get_column_distribution(
    df: pd.DataFrame,
    column: str,
    *,
    bins: int = 20,
    max_categories: int = 20,
) -> pd.Series:
    """Build histogram bins for numeric columns or top categories otherwise."""
    if column not in df.columns:
        raise ValueError(f"Column '{column}' was not found in the dataset.")
    if bins < 1 or max_categories < 1:
        raise ValueError("bins and max_categories must both be positive.")

    values = df[column].dropna()
    if is_numeric_dtype(df[column]):
        values = values[np.isfinite(values)]
        if values.empty:
            return pd.Series(dtype="int64", name="count")
        if values.nunique() > 1:
            bin_count = min(bins, int(values.nunique()))
            counts = pd.cut(values, bins=bin_count, include_lowest=True).value_counts(
                sort=False
            )
            counts.name = "count"
            return counts
        counts = values.value_counts().sort_index()
        counts.name = "count"
        return counts

    categories = df[column].where(df[column].notna(), "Missing").astype(str)
    counts = categories.value_counts().head(max_categories)
    counts.name = "count"
    return counts
