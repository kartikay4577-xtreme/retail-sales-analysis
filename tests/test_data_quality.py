import unittest

import pandas as pd

from data_quality import validate_and_clean


class ValidateAndCleanTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame([{
            "order_id": "ORD-00001",
            "order_date": "2023-01-05",
            "customer_id": "CUST-1001",
            "customer_segment": "Consumer",
            "region": "North",
            "product_category": "Technology",
            "product_name": "Laptop",
            "quantity": 2,
            "unit_price": 100.00,
            "discount": 0.10,
            "revenue": 180.00,
            "profit": 32.40,
        }])

    def test_valid_data_is_returned_with_datetime(self):
        result = validate_and_clean(self.data)
        self.assertEqual(len(result), 1)
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(result["order_date"]))

    def test_duplicate_order_id_is_rejected(self):
        duplicated = pd.concat([self.data, self.data], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate_and_clean(duplicated)

    def test_invalid_discount_is_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "discount"] = 0.15
        with self.assertRaisesRegex(ValueError, "discount"):
            validate_and_clean(invalid)

    def test_incorrect_revenue_is_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "revenue"] = 200.00
        with self.assertRaisesRegex(ValueError, "revenue"):
            validate_and_clean(invalid)

    def test_valid_half_cent_rounding_is_accepted(self):
        rounded = self.data.copy()
        rounded.loc[0, "quantity"] = 5
        rounded.loc[0, "unit_price"] = 19.07
        rounded.loc[0, "discount"] = 0.10
        rounded.loc[0, "revenue"] = 85.81
        self.assertEqual(len(validate_and_clean(rounded)), 1)

    def test_missing_required_column_is_rejected(self):
        invalid = self.data.drop(columns=["profit"])
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            validate_and_clean(invalid)


if __name__ == "__main__":
    unittest.main()
