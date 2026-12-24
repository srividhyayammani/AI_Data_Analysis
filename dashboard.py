"""Interactive EDA dashboard for a user-supplied CSV dataset."""
from __future__ import annotations

import pandas as pd
import streamlit as st

st.set_page_config(page_title="AI Data Analysis", page_icon="📊", layout="wide")
st.title("AI Data Analysis Dashboard")
st.write("Upload a CSV file to inspect its structure, data quality, summary statistics and charts.")

uploaded_file = st.file_uploader("Upload your CSV dataset", type=["csv"])
if uploaded_file is None:
    st.info("Upload a CSV file to begin. Your file is processed in this session.")
    st.stop()

try:
    df = pd.read_csv(uploaded_file)
except Exception as exc:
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

left, right = st.columns(2)
with left:
    st.subheader("Column data types")
    st.dataframe(df.dtypes.astype(str).rename("dtype"), use_container_width=True)
with right:
    st.subheader("Missing values")
    missing = df.isna().sum().rename("missing_count").to_frame()
    missing["missing_percent"] = (missing["missing_count"] / len(df) * 100).round(2)
    st.dataframe(missing, use_container_width=True)

if numeric_columns:
    st.subheader("Numeric summary")
    st.dataframe(df[numeric_columns].describe().T, use_container_width=True)

st.subheader("Explore a column")
column = st.selectbox("Choose a column", df.columns.tolist())
if column in numeric_columns:
    st.bar_chart(df[column].dropna().value_counts().sort_index().head(30))
else:
    counts = df[column].fillna("Missing").astype(str).value_counts().head(20)
    st.bar_chart(counts)

if len(numeric_columns) >= 2:
    st.subheader("Relationship between numeric columns")
    x_col = st.selectbox("X axis", numeric_columns, key="x_axis")
    y_col = st.selectbox("Y axis", [c for c in numeric_columns if c != x_col], key="y_axis")
    st.scatter_chart(df[[x_col, y_col]].dropna(), x=x_col, y=y_col)

st.caption("This dashboard performs exploratory analysis; it does not claim causal relationships or predictive accuracy.")
