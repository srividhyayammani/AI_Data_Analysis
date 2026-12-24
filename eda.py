"""Reusable, schema-aware chart helpers for the voice assistant."""
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def _require_columns(df, columns):
    missing = [column for column in columns if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")


def _numeric_series(df, column):
    _require_columns(df, [column])
    values = pd.to_numeric(df[column], errors="coerce").dropna()
    if values.empty:
        raise ValueError(f"Column '{column}' has no valid numeric values.")
    return values


def show_histogram(df):
    values = _numeric_series(df, "rating")
    fig, ax = plt.subplots()
    ax.hist(values, bins=20, edgecolor="black")
    ax.set(title="Rating distribution", xlabel="Rating", ylabel="Frequency")
    fig.tight_layout()
    plt.show()


def show_line(df):
    values = _numeric_series(df, "actual_price")
    fig, ax = plt.subplots()
    ax.plot(values.reset_index(drop=True))
    ax.set(title="Actual price by row", xlabel="Row", ylabel="Actual price")
    fig.tight_layout()
    plt.show()


def show_heatmap(df):
    _require_columns(df, ["actual_price", "discounted_price", "rating"])
    numeric = df[["actual_price", "discounted_price", "rating"]].apply(
        pd.to_numeric, errors="coerce"
    )
    if numeric.dropna(how="all").empty:
        raise ValueError("No valid numeric values are available for the heatmap.")
    fig, ax = plt.subplots()
    sns.heatmap(numeric.corr(), annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Numeric feature correlation")
    fig.tight_layout()
    plt.show()


def show_scatter(df):
    _require_columns(df, ["actual_price", "rating"])
    plot_data = df[["actual_price", "rating"]].apply(pd.to_numeric, errors="coerce").dropna()
    if plot_data.empty:
        raise ValueError("No valid price/rating pairs are available.")
    fig, ax = plt.subplots()
    ax.scatter(plot_data["actual_price"], plot_data["rating"], alpha=0.6)
    ax.set(xlabel="Actual price", ylabel="Rating", title="Price vs rating")
    fig.tight_layout()
    plt.show()


def show_bar(df):
    _require_columns(df, ["product_name"])
    top_products = df["product_name"].dropna().astype(str).value_counts().head(10)
    if top_products.empty:
        raise ValueError("No product names are available.")
    fig, ax = plt.subplots()
    ax.barh(top_products.index[::-1], top_products.values[::-1])
    ax.set(title="Most frequent product names", xlabel="Rows", ylabel="Product")
    fig.tight_layout()
    plt.show()


def show_pie(df):
    values = _numeric_series(df, "rating")
    rating_counts = values.round().value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.pie(rating_counts.values, labels=rating_counts.index, autopct="%1.1f%%")
    ax.set_title("Rounded rating distribution")
    fig.tight_layout()
    plt.show()


def show_box(df):
    values = _numeric_series(df, "actual_price")
    fig, ax = plt.subplots()
    sns.boxplot(x=values, ax=ax)
    ax.set_title("Actual price distribution")
    fig.tight_layout()
    plt.show()
