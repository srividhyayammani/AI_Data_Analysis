import pandas as pd

from dashboard_utils import normalize_amazon_numeric_columns


def test_normalize_amazon_style_currency_and_numeric_columns():
    frame = pd.DataFrame({
        "actual_price": ["₹1,299.00", "₹2,499.00"],
        "discounted_price": ["₹999.00", "₹1,999.00"],
        "rating": ["4.5", "invalid"],
        "rating_count": ["1,234", "50"],
        "discount_percentage": ["23.1", "20"],
    })

    result = normalize_amazon_numeric_columns(frame)

    assert result["actual_price"].tolist() == [1299.0, 2499.0]
    assert result["discounted_price"].tolist() == [999.0, 1999.0]
    assert result.loc[0, "rating"] == 4.5
    assert pd.isna(result.loc[1, "rating"])
    assert result["rating_count"].tolist() == [1234, 50]
    assert result["discount_percentage"].tolist() == [23.1, 20.0]
    assert isinstance(frame.loc[0, "actual_price"], str)
