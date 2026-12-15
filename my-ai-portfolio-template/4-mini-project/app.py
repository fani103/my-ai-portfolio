```python
import os

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="HR Attrition Insight Generator",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# GROQ API CONFIGURATION
# --------------------------------------------------

load_dotenv()

try:
    api_key = (
        st.secrets.get("GROQ_API_KEY")
        or os.getenv("GROQ_API_KEY")
    )
except Exception:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error(
        "Groq API key not found. "
        "Please configure GROQ_API_KEY in "
        "Streamlit Cloud Secrets or your local .env file."
    )
    st.stop()

try:
    client = Groq(api_key=api_key)
except Exception as e:
    st.error(f"Groq configuration error: {e}")
    st.stop()


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("HR Attrition Insight Generator")

st.write(
    "Upload employee data and generate AI-powered "
    "HR insights using statistical analysis and Groq AI."
)

st.divider()


# --------------------------------------------------
# CSV UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Employee CSV File",
    type=["csv"]
)


if uploaded_file is not None:

    try:
        # Read CSV
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("Uploaded CSV is empty.")
            st.stop()

        # Validate required columns
        required_columns = [
            "Department",
            "Attrition"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            st.error(
                "Missing required columns: "
                + ", ".join(missing_columns)
            )
            st.stop()

        # Clean data
        df["Department"] = (
            df["Department"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        df["Attrition"] = (
            df["Attrition"]
            .astype(str)
            .str.strip()
            .str.title()
        )

        if not df["Attrition"].isin(["Yes", "No"]).all():
            st.error(
                "Attrition values must contain only Yes or No."
            )
            st.stop()

        # Check department values
        if (df["Department"] == "").any():
            df["Department"] = df["Department"].replace(
                "", "Unknown"
            )

        st.success("Dataset uploaded successfully!")

        # --------------------------------------------------
        # EMPLOYEE DATASET
        # --------------------------------------------------

        st.subheader("Employee Dataset")

        st.dataframe(
            df,
            use_container_width=True
        )

        # --------------------------------------------------
        # OVERALL ATTRITION STATISTICS
        # --------------------------------------------------

        total = len(df)

        left = int(
            (df["Attrition"] == "Yes").sum()
        )

        retained = int(
            (df["Attrition"] == "No").sum()
        )

        overall_rate = (
            left / total * 100
            if total > 0
            else 0
        )

        st.subheader("Overall Employee Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Employees",
            total
        )

        col2.metric(
            "Employees Left",
            left
        )

        col3.metric(
            "Attrition Rate",
            f"{overall_rate:.2f}%"
        )

        # --------------------------------------------------
        # DEPARTMENT-WISE ANALYSIS
        # --------------------------------------------------

        st.subheader("Department-wise Attrition")

        summary = (
            df.groupby("Department")
            .agg(
                Total_Employees=("Attrition", "count"),
                Employees_Left=(
                    "Attrition",
                    lambda x: (x == "Yes").sum()
                )
            )
            .reset_index()
        )

        summary["Attrition_Rate"] = (
            summary["Employees_Left"]
            / summary["Total_Employees"]
            * 100
        )

        summary = summary.sort_values(
            "Attrition_Rate",
            ascending=False
        )

        st.dataframe(
            summary.style.format({
                "Attrition_Rate": "{:.2f}%"
            }),
            use_container_width=True
        )

        st.subheader("Department Attrition Rate Chart")

        st.bar_chart(
            summary.set_index("Department")[
                "Attrition_Rate"
            ]
        )

        # Identify department metrics
        highest_rate_department = summary.iloc[0]

        highest_leavers_department = summary.loc[
            summary["Employees_Left"].idxmax()
        ]

        st.info(
            f"Highest attrition rate: "
            f"{highest_rate_department['Department']} "
            f"({highest_rate_department['Attrition_Rate']:.2f}%)."
        )

        st.info(
            f"Highest number of employees left: "
            f"{highest_leavers_department['Department']} "
            f"({int(highest_leavers_department['Employees_Left'])} employees)."
        )

        # --------------------------------------------------
        # AI ANALYSIS
        # --------------------------------------------------

        st.divider()

        st.subheader("AI-Powered HR Analysis")

        if st.button(
            "Generate AI Analysis",
            type="primary",
            use_container_width=True
        ):

            with st.spinner(
                "Analyzing employee data and generating report..."
            ):

                try:

                    # Numeric HR factors
                    numeric_columns = [
                        "Age",
                        "Tenure_Years",
                        "Monthly_Income_INR",
                        "Job_Satisfaction_1_to_4",
                        "Work_Life_Balance_1_to_4",
                        "Years_Since_Last_Promotion",
                        "Training_Hours_Last_Year",
                        "Manager_Rating_1_to_4"
                    ]

                    available_columns = [
                        col for col in numeric_columns
                        if col in df.columns
                    ]

                    if available_columns:

                        numeric_data = df[
                            available_columns
                        ].apply(
                            pd.to_numeric,
                            errors="coerce"
                        )

                        factor_df = numeric_data.copy()

                        factor_df["Attrition"] = df[
                            "Attrition"
                        ].values

                        factors = (
                            factor_df.groupby("Attrition")[
                                available_columns
                            ]
                            .mean()
                            .round(2)
                            .to_string()
                        )

                    else:
                        factors = (
                            "No supported numeric HR factors "
                            "were found in the uploaded dataset."
                        )

                    department_data = summary.to_string(
                        index=False
                    )

                    # AI prompt
                    prompt = f"""
You are an experienced HR data analyst.

Analyze the following verified HR statistics.

OVERALL STATISTICS:
Total employees: {total}
Employees left: {left}
Employees retained: {retained}
Overall attrition rate: {overall_rate:.2f}%

DEPARTMENT STATISTICS:
{department_data}

EMPLOYEE FACTOR COMPARISON:
{factors}

Prepare a complete professional HR leadership report
with these sections:

1. Executive Summary
2. Department with Highest Attrition
3. Department-wise Attrition Findings
4. Employee Factor Analysis
5. Potential Reasons for Attrition
6. Employee Retention Risks
7. Recommendations for HR Management
8. Final Conclusion

IMPORTANT INSTRUCTIONS:

- Include exact employee counts and percentages.
- Identify the department with the highest number of leavers.
- Identify the department with the highest attrition rate.
- Explain the difference between these measurements.
- Use only the supplied statistics.
- Do not invent missing figures.
- Clearly distinguish observed patterns from possible causes.
- Do not claim that correlation proves causation.
- If data is unavailable, clearly mention it.
- Provide practical HR recommendations.
- Complete every section.
- Use clear professional language.
"""

                    # Groq API request
                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are a professional HR analytics "
                                    "consultant. Generate accurate, "
                                    "complete and evidence-based reports. "
                                    "Never invent statistics."
                                )
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=0.3,
                        max_completion_tokens=3000
                    )

                    result = (
                        response.choices[0].message.content
                    )

                    finish_reason = (
                        response.choices[0].finish_reason
                    )

                    # Display report
                    st.subheader("AI Attrition Analysis")

                    if result and result.strip():

                        st.markdown(result)

                        if finish_reason == "length":
                            st.warning(
                                "The report reached the token limit "
                                "and may be incomplete."
                            )
                        else:
                            st.success(
                                "AI analysis completed successfully!"
                            )

                        st.download_button(
                            label="Download AI Report",
                            data=result,
                            file_name="HR_Attrition_Report.txt",
                            mime="text/plain",
                            use_container_width=True
                        )

                    else:
                        st.error(
                            "AI returned an empty response. "
                            "Please try again."
                        )

                except Exception as e:
                    st.error(
                        f"AI analysis failed: {str(e)}"
                    )

    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV file contains no data.")

    except pd.errors.ParserError:
        st.error(
            "Unable to read the CSV file. "
            "Please upload a valid CSV."
        )

    except Exception as e:
        st.error(f"Application error: {str(e)}")

else:
    st.info(
        "Please upload an employee CSV file to begin analysis."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "HR Attrition Insight Generator | "
    "Powered by Streamlit, Pandas and Groq AI"
)
```
