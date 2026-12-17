# Bug Found and Fixed

**Project:** HR Attrition Insight Generator (`4-mini-project/app.py`)
**AI tool used:** Claude (code review) and Groq gpt-oss-120b (inside the app)

## 1. What the code does
The app compares employees who left with employees who stayed. It averages 8 numeric columns (age, tenure, income, satisfaction and so on) for "Yes" and "No" attrition and sends that table to the AI to write the HR report.

## 2. The bug
While reviewing the code with AI, I checked the sample CSV and found that **`Monthly_Income_INR` is 11,000,000 in all 100 rows**. The old code still sent it to the AI as an "employee factor".

```python
# Original code (buggy): every numeric column is used, even if it never changes
available_columns = [col for col in numeric_columns if col in df.columns]
numeric_data = df[available_columns].apply(pd.to_numeric, errors="coerce")
```

**Output of the buggy version** (leavers vs stayers):

```
Attrition                            No          Yes
Monthly_Income_INR          11000000.00  11000000.00
```

**Why it matters:** the AI report shows income as a factor, but income is the same for everyone, so it can say nothing about attrition. Users could be misled, and an exported income column with a mistake would go unnoticed.

## 3. How I found it
**Prompt I gave the AI:**
> Review my Streamlit app and my sample CSV. Check whether every column used in the factor analysis can really explain attrition. List any data problems with proof.

The AI suggested checking `nunique()` for each column. I ran it myself: `Monthly_Income_INR` has only **1** unique value, all others have 4 to 35.

## 4. The fix
```python
# Fixed code: skip columns that have the same value in every row, and warn the user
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

## 5. Test (run `python bug_demo.py`)
```
Unique values in Monthly_Income_INR: 1

=== BEFORE (buggy) ===
Attrition                            No          Yes
Age                               39.63        39.70
Tenure_Years                       7.04         7.65
Monthly_Income_INR          11000000.00  11000000.00
Job_Satisfaction_1_to_4            2.77         2.56
Work_Life_Balance_1_to_4           2.68         2.63
Years_Since_Last_Promotion         4.00         4.16
Training_Hours_Last_Year           4.37         4.60
Manager_Rating_1_to_4              3.02         2.88

=== AFTER (fixed) ===
Skipped columns: ['Monthly_Income_INR']
Attrition                      No    Yes
Age                         39.63  39.70
Tenure_Years                 7.04   7.65
Job_Satisfaction_1_to_4      2.77   2.56
Work_Life_Balance_1_to_4     2.68   2.63
Years_Since_Last_Promotion   4.00   4.16
Training_Hours_Last_Year     4.37   4.60
Manager_Rating_1_to_4        3.02   2.88

Test passed: constant column is skipped.
```

| Check | Before | After |
|-------|--------|-------|
| Income column sent to AI | Yes (same value for everyone) | No, skipped |
| User told about the problem | No | Yes, warning shown |
| Other 7 factors | Used | Still used, values unchanged |

## 6. Lesson learned
- AI output is only as good as the data I give it. Always check data quality before trusting a report.
- Asking the AI to **prove** a problem (with a check I can run) works better than asking "is my code OK?".
- I ran the check myself and tested the fix before using it.

## 7. Follow-up (not fixed yet)
The income value 11,000,000 per month is also unrealistic. The sample CSV itself should be regenerated with realistic salaries.
