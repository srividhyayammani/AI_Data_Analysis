import pandas as pd
import pytest

from main import load_dataset


def test_load_dataset_normalizes_currency_and_numeric_columns(tmp_path):
    csv_path = tmp_path / "products.csv"
    csv_path.write_text(
        "product_name,actual_price,discounted_price,rating\n"
        "A,₹1,299,999,4.5\n"
        "B,₹2,499,1,999,invalid\n",
        encoding="utf-8",
    )

    # Commas inside unquoted currency values are not valid CSV fields;
    # use quoted values to preserve each price as one column.
    csv_path.write_text(
        'product_name,actual_price,discounted_price,rating\n'
        'A,"₹1,299","₹999",4.5\n'
        'B,"₹2,499","₹1,999",invalid\n',
        encoding="utf-8",
    )

    frame = load_dataset(csv_path)

    assert frame["actual_price"].tolist() == [1299, 2499]
    assert frame["discounted_price"].tolist() == [999, 1999]
    assert frame.loc[0, "rating"] == 4.5
    assert pd.isna(frame.loc[1, "rating"])


def test_load_dataset_keeps_optional_columns_optional(tmp_path):
    csv_path = tmp_path / "minimal.csv"
    csv_path.write_text("product_name\nA\nB\n", encoding="utf-8")

    frame = load_dataset(csv_path)

    assert frame["product_name"].tolist() == ["A", "B"]


def test_load_dataset_reports_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError, match="Pass its location with --data"):
        load_dataset(tmp_path / "missing.csv")
