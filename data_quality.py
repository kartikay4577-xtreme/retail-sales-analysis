"""Basic validation and cleaning helpers for the retail sales dataset."""

import pandas as pd

REQUIRED_COLUMNS = {
    "order_id", "order_date", "customer_id", "customer_segment", "region",
    "product_category", "product_name", "quantity", "unit_price",
    "discount", "revenue", "profit",
}
ALLOWED_DISCOUNTS = {0.0, 0.1, 0.2}


def validate_and_clean(data):
    """Return a validated copy; raise ValueError when required data is invalid."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Expected a pandas DataFrame.")

    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        raise ValueError(
            "Missing required columns: " + ", ".join(sorted(missing_columns))
        )

    cleaned = data.copy()
    cleaned.columns = cleaned.columns.str.strip()

    if cleaned.empty:
        raise ValueError("The dataset is empty.")

    if cleaned["order_id"].isna().any():
        raise ValueError("order_id contains missing values.")
    if cleaned["order_id"].duplicated().any():
        raise ValueError("order_id contains duplicate values.")

    required_values = [
        "order_date", "customer_id", "customer_segment", "region",
        "product_category", "product_name", "quantity", "unit_price",
        "discount", "revenue", "profit",
    ]
    if cleaned[required_values].isna().any().any():
        raise ValueError("Required fields contain missing values.")

    cleaned["order_date"] = pd.to_datetime(
        cleaned["order_date"], errors="coerce"
    )
    if cleaned["order_date"].isna().any():
        raise ValueError("order_date contains invalid dates.")

    numeric_columns = [
        "quantity", "unit_price", "discount", "revenue", "profit"
    ]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
    if cleaned[numeric_columns].isna().any().any():
        raise ValueError("A numeric field contains a non-numeric value.")

    if (cleaned["quantity"] <= 0).any():
        raise ValueError("quantity must be greater than zero.")
    if (cleaned["unit_price"] <= 0).any():
        raise ValueError("unit_price must be greater than zero.")
    if not cleaned["discount"].isin(ALLOWED_DISCOUNTS).all():
        raise ValueError("discount must be one of 0, 0.10 or 0.20.")
    if (cleaned["revenue"] < 0).any() or (cleaned["profit"] < 0).any():
        raise ValueError("revenue and profit cannot be negative.")

    expected_revenue = (
        cleaned["unit_price"] * cleaned["quantity"]
        * (1 - cleaned["discount"])
    )
    # Revenue is stored to two decimal places. Allow half a cent of rounding
    # difference because the generator uses Python's round() on binary floats.
    rounding_difference = (expected_revenue - cleaned["revenue"]).abs()
    if (rounding_difference > 0.0051).any():
        raise ValueError("revenue does not match price × quantity × (1 - discount).")

    return cleaned.sort_values("order_date").reset_index(drop=True)
