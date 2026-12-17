"""Regression tests for the CSV header bug.

Run:  python -m unittest test_data_utils -v
Needs: pandas
"""
import io
import unittest

import pandas as pd

from data_utils import find_missing_columns, normalize_headers

REQUIRED = ["Department", "Attrition"]


def read(csv_text):
    return pd.read_csv(io.StringIO(csv_text))


class HeaderTests(unittest.TestCase):
    def test_padded_headers_are_rejected_without_fix(self):
        """Shows the original bug: padded headers look 'missing'."""
        df = read(" Department , Attrition \nIT,Yes\nHR,No\n")
        self.assertEqual(find_missing_columns(df, REQUIRED), REQUIRED)

    def test_padded_headers_are_accepted_with_fix(self):
        """After normalize_headers the same CSV is accepted."""
        df = normalize_headers(read(" Department , Attrition \nIT,Yes\nHR,No\n"))
        self.assertEqual(find_missing_columns(df, REQUIRED), [])
        self.assertEqual(list(df.columns), ["Department", "Attrition"])

    def test_clean_headers_still_work(self):
        df = normalize_headers(read("Department,Attrition\nIT,Yes\n"))
        self.assertEqual(find_missing_columns(df, REQUIRED), [])

    def test_really_missing_column_is_still_reported(self):
        df = normalize_headers(read(" Department ,Age\nIT,30\n"))
        self.assertEqual(find_missing_columns(df, REQUIRED), ["Attrition"])

    def test_data_values_are_not_changed(self):
        df = normalize_headers(read(" Department , Attrition \nIT,Yes\n"))
        self.assertEqual(df["Department"].tolist(), ["IT"])
        self.assertEqual(df["Attrition"].tolist(), ["Yes"])


if __name__ == "__main__":
    unittest.main()
