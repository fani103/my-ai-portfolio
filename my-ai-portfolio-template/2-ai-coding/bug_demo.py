"""
Bug demo: constant column sent to the AI as an "HR factor".

Run:  python bug_demo.py
Needs: pandas
"""
from pathlib import Path
import pandas as pd

CSV = Path(__file__).resolve().parent.parent / "4-mini-project" / "hr_attrition_100_employees.csv"

NUMERIC_COLUMNS = [
    "Age", "Tenure_Years", "Monthly_Income_INR",
    "Job_Satisfaction_1_to_4", "Work_Life_Balance_1_to_4",
    "Years_Since_Last_Promotion", "Training_Hours_Last_Year",
    "Manager_Rating_1_to_4",
]


def factors_before(df):
    """Original logic: every numeric column goes to the AI prompt."""
    cols = [c for c in NUMERIC_COLUMNS if c in df.columns]
    data = df[cols].apply(pd.to_numeric, errors="coerce")
    data["Attrition"] = df["Attrition"].values
    return data.groupby("Attrition")[cols].mean().round(2).T.to_string(), []


def factors_after(df):
    """Fixed logic: columns with one repeated value are skipped."""
    cols = [c for c in NUMERIC_COLUMNS if c in df.columns]
    data = df[cols].apply(pd.to_numeric, errors="coerce")
    skipped = [c for c in cols if data[c].nunique(dropna=True) <= 1]
    cols = [c for c in cols if c not in skipped]
    data = data[cols].copy()
    data["Attrition"] = df["Attrition"].values
    return data.groupby("Attrition")[cols].mean().round(2).T.to_string(), skipped


if __name__ == "__main__":
    df = pd.read_csv(CSV)
    print("Unique values in Monthly_Income_INR:", df["Monthly_Income_INR"].nunique())
    print("\n=== BEFORE (buggy) ===")
    print(factors_before(df)[0])
    table, skipped = factors_after(df)
    print("\n=== AFTER (fixed) ===")
    print("Skipped columns:", skipped)
    print(table)
    assert "Monthly_Income_INR" in skipped
    assert "Monthly_Income_INR" not in table
    print("\nTest passed: constant column is skipped.")
