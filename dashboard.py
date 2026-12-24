"""Interactive EDA dashboard for a user-supplied CSV dataset."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard_utils import build_data_quality_report, get_column_distribution

st.set_page_config(page_title="AI Data Analysis", page_icon="📊", layout="wide")
st.title("AI Data Analysis Dashboard")
st.write("Upload a CSV file to inspect its structure, data quality, summary statistics and charts.")

uploaded_file = st.file_uploader("Upload your CSV dataset", type=["csv"])
if uploaded_file is None:
    st.info("Upload a CSV file to begin. Your file is processed in this session.")
    st.stop()

try:
    df = pd.read_csv(uploaded_file)
except (UnicodeDecodeError, pd.errors.ParserError, OSError, ValueError) as exc:
    st.error(f"Could not read this CSV file: {exc}")
    st.stop()

if df.empty:
    st.warning("The uploaded dataset has no rows.")
    st.stop()

numeric_columns = df.select_dtypes(include="number").columns.tolist()
c1, c2, c3 = st.columns(3)
c1.metric("Rows", f"{len(df):,}")
c2.metric("Columns", f"{len(df.columns):,}")
c3.metric("Duplicate rows", f"{int(df.duplicated().sum()):,}")

with st.expander("Data preview", expanded=True):
    st.dataframe(df.head(20), use_container_width=True)

st.subheader("Data quality report")
quality_report = build_data_quality_report(df)
st.dataframe(quality_report, use_container_width=True)
st.download_button(
    "Download data quality report",
    data=quality_report.to_csv(index=True).encode("utf-8"),
    file_name="data_quality_report.csv",
    mime="text/csv",
)

if numeric_columns:
    st.subheader("Numeric summary")
    st.dataframe(df[numeric_columns].describe().T, use_container_width=True)

st.subheader("Explore a column")
column = st.selectbox("Choose a column", df.columns.tolist())
distribution = get_column_distribution(df, column)
if distribution.empty:
    st.info(f"No non-missing values are available in '{column}'.")
else:
    st.bar_chart(distribution)

if len(numeric_columns) >= 2:
    st.subheader("Relationship between numeric columns")
    x_col = st.selectbox("X axis", numeric_columns, key="x_axis")
    y_col = st.selectbox("Y axis", [c for c in numeric_columns if c != x_col], key="y_axis")
    st.scatter_chart(df[[x_col, y_col]].dropna(), x=x_col, y=y_col)

st.caption("This dashboard performs exploratory analysis; it does not claim causal relationships or predictive accuracy.")
