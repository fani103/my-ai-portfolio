# Bugs Found and Fixed

**Project:** HR Attrition Insight Generator (`4-mini-project/`)
**AI tool used:** Claude (code review and test ideas)

I found and fixed **two bugs** in my mini-project. Both fixes are in the code and both have tests.

---

## Bug 1: CSV headers with extra spaces were rejected

### Problem
If a CSV had column names with extra spaces, such as ` Department ` instead of `Department`, the app showed **"Missing required columns"** even though the columns were there.

### Cause
The original validation compared the exact column names without trimming spaces.

```python
# Original code (buggy)
missing_columns = [
    col for col in required_columns
    if col not in df.columns
]
```

### Fix
New helper functions in `data_utils.py`, used by `app.py`:

```python
def normalize_headers(df):
    df = df.copy()
    df.columns = df.columns.astype(str).str.strip()
    return df

def find_missing_columns(df, required_columns):
    return [col for col in required_columns if col not in df.columns]
```

`app.py` now calls `df = normalize_headers(df)` right after `pd.read_csv(...)`, before the columns are validated.

### Regression test
File: `4-mini-project/test_data_utils.py`. Run:

```bash
cd my-ai-portfolio-template/4-mini-project
python -m unittest test_data_utils -v
```

Result:

```
test_clean_headers_still_work (test_data_utils.HeaderTests.test_clean_headers_still_work) ... ok
test_data_values_are_not_changed (test_data_utils.HeaderTests.test_data_values_are_not_changed) ... ok
After normalize_headers the same CSV is accepted. ... ok
Shows the original bug: padded headers look 'missing'. ... ok
test_really_missing_column_is_still_reported (test_data_utils.HeaderTests.test_really_missing_column_is_still_reported) ... ok
Ran 5 tests in 0.008s
OK
```

| Test | What it proves |
|------|----------------|
| padded headers rejected without fix | The original bug is real |
| padded headers accepted with fix | The fix works |
| clean headers still work | Nothing else broke |
| really missing column still reported | Validation still catches real errors |
| data values not changed | Only headers are cleaned |

---

## Bug 2: A column with the same value for every employee was sent to the AI

### Problem
In my sample CSV, `Monthly_Income_INR` is **11,000,000 for all 100 employees**. The app still sent it to the AI as a factor that explains attrition, but a column that never changes cannot explain who leaves.

### Proof
`nunique()` showed **1** unique value for income, while the other numeric columns have 4 to 35.

```
Attrition                            No          Yes
Monthly_Income_INR          11000000.00  11000000.00
```

### Fix
The app now skips any numeric column with one repeated value and shows a warning to the user.

```python
constant_columns = [
    col for col in available_columns
    if numeric_data[col].nunique(dropna=True) <= 1
]

if constant_columns:
    st.warning(
        "These columns have the same value in every row, so they were left "
        "out of the factor analysis: " + ", ".join(constant_columns)
    )
    available_columns = [c for c in available_columns if c not in constant_columns]
```

### Test
Run `python bug_demo.py` in this folder. It prints BEFORE and AFTER and ends with "Test passed: constant column is skipped."

---

## Summary

| | Bug 1: header spaces | Bug 2: constant column |
|---|---|---|
| Symptom | Valid CSV rejected | Misleading AI report |
| Fixed in | `data_utils.py`, `app.py` | `app.py` |
| Test | `test_data_utils.py` (5 tests) | `bug_demo.py` |

## Lessons learned
- Real user CSV files are messy. Clean inputs (headers, spaces) before validating them.
- Check data quality before trusting an AI report.
- Write a test that fails without the fix and passes with it.
- I ran every test myself instead of trusting the AI's answer.

## Follow-up (not fixed yet)
The income value of 11,000,000 per month is unrealistic. The sample CSV should be regenerated with realistic salaries.
