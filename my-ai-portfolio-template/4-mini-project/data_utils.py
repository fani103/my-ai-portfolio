"""Small helper functions for the HR Attrition Insight Generator.

Kept in a separate file so they can be tested without starting Streamlit.
"""
import pandas as pd


def normalize_headers(df: pd.DataFrame) -> pd.DataFrame:
    """Remove leading/trailing spaces from every column name.

    Bug fixed: a CSV with headers like " Department " was treated as
    missing the required column "Department".
    """
    df = df.copy()
    df.columns = df.columns.astype(str).str.strip()
    return df


def find_missing_columns(df: pd.DataFrame, required_columns) -> list:
    """Return the required columns that are not present in the dataframe."""
    return [col for col in required_columns if col not in df.columns]
