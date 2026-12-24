import pandas as pd
import pytest

from dashboard_utils import build_data_quality_report, get_column_distribution


def test_quality_report_includes_dtype_missingness_and_unique_counts():
    frame = pd.DataFrame({
        "age": [20, None, 20, 30],
        "city": ["A", "B", None, "A"],
    })

    report = build_data_quality_report(frame)

    assert report.loc["age", "dtype"] == "float64"
    assert report.loc["age", "missing_count"] == 1
    assert report.loc["age", "missing_percent"] == 25.0
    assert report.loc["age", "unique_values"] == 2
    assert report.loc["city", "unique_values"] == 2


def test_quality_report_handles_empty_dataframe():
    report = build_data_quality_report(pd.DataFrame({"value": pd.Series(dtype=float)}))
    assert report.loc["value", "missing_percent"] == 0.0


def test_numeric_distribution_uses_histogram_bins():
    frame = pd.DataFrame({"amount": [1, 2, 3, 4, 5, None]})

    distribution = get_column_distribution(frame, "amount", bins=3)

    assert len(distribution) == 3
    assert distribution.sum() == 5


def test_constant_numeric_column_uses_value_counts():
    distribution = get_column_distribution(pd.DataFrame({"score": [4, 4, 4]}), "score")
    assert distribution.to_dict() == {4: 3}


def test_categorical_distribution_includes_missing_and_limits_categories():
    frame = pd.DataFrame({"group": ["A", "A", "B", None, "C"]})

    distribution = get_column_distribution(frame, "group", max_categories=2)

    assert distribution.to_dict() == {"A": 2, "B": 1}
    assert distribution.sum() == 3


def test_distribution_rejects_unknown_column_and_invalid_limits():
    frame = pd.DataFrame({"x": [1, 2]})
    with pytest.raises(ValueError, match="not found"):
        get_column_distribution(frame, "missing")
    with pytest.raises(ValueError, match="positive"):
        get_column_distribution(frame, "x", bins=0)


def test_numeric_distribution_ignores_infinite_values():
    frame = pd.DataFrame({"amount": [1.0, 2.0, float("inf"), float("-inf")]})

    distribution = get_column_distribution(frame, "amount", bins=5)

    assert distribution.sum() == 2


def test_numeric_distribution_returns_empty_when_only_infinite_values():
    frame = pd.DataFrame({"amount": [float("inf"), float("-inf")]})

    distribution = get_column_distribution(frame, "amount")

    assert distribution.empty
