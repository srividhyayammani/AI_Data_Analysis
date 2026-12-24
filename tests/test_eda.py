import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import pytest
from unittest.mock import patch

import eda


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "rating": [4.0, 3.5, 5.0],
        "actual_price": [100.0, 200.0, 150.0],
        "discounted_price": [80.0, 160.0, 120.0],
        "product_name": ["A", "B", "A"],
    })


def test_numeric_series_converts_and_drops_invalid_values():
    frame = pd.DataFrame({"rating": ["4.5", "bad", "3.0"]})
    result = eda._numeric_series(frame, "rating")
    assert result.tolist() == [4.5, 3.0]


def test_numeric_series_rejects_missing_column():
    with pytest.raises(ValueError, match="missing required columns"):
        eda._numeric_series(pd.DataFrame({"other": [1]}), "rating")


def test_numeric_series_rejects_non_numeric_column():
    with pytest.raises(ValueError, match="no valid numeric values"):
        eda._numeric_series(pd.DataFrame({"rating": ["bad", None]}), "rating")


@pytest.mark.parametrize("chart_function", [
    eda.show_histogram,
    eda.show_line,
    eda.show_heatmap,
    eda.show_scatter,
    eda.show_bar,
    eda.show_pie,
    eda.show_box,
])
def test_chart_helpers_render_without_errors(sample_data, chart_function):
    with patch.object(plt, "show"):
        chart_function(sample_data)
    plt.close("all")


def test_chart_helper_reports_missing_expected_columns():
    with pytest.raises(ValueError, match="missing required columns"):
        eda.show_scatter(pd.DataFrame({"rating": [4.0]}))
