
import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

# Groq configuration
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found in .env")
    st.stop()

client = Groq(api_key=api_key)

# Streamlit application
st.title("HR Attrition Insight Generator")
st.write("Upload employee data and generate AI-powered HR insights.")

# CSV uploader
uploaded_file = st.file_uploader(
    "Upload Employee CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("Uploaded CSV is empty.")
            st.stop()

        required_columns = ["Department", "Attrition"]

        if not all(col in df.columns for col in required_columns):
            st.error("CSV must contain Department and Attrition columns.")
            st.stop()

        df["Department"] = df["Department"].fillna("Unknown")
        df["Attrition"] = df["Attrition"].astype(str).str.strip().str.title()

        if not df["Attrition"].isin(["Yes", "No"]).all():
            st.error("Attrition values must be Yes or No.")
            st.stop()

        st.success("Dataset uploaded successfully!")

        st.subheader("Employee Dataset")
        st.dataframe(df, use_container_width=True)

        # Overall statistics
        total = len(df)
        left = (df["Attrition"] == "Yes").sum()
        retained = (df["Attrition"] == "No").sum()
        overall_rate = (left / total) * 100

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Employees", total)
        col2.metric("Employees Left", int(left))
        col3.metric("Attrition Rate", f"{overall_rate:.2f}%")

        # Department analysis
        st.subheader("Department-wise Attrition")

        summary = df.groupby("Department").agg(
            Total_Employees=("Attrition", "count"),
            Employees_Left=(
                "Attrition",
                lambda x: (x == "Yes").sum()
            )
        ).reset_index()

        summary["Attrition_Rate"] = (
            summary["Employees_Left"] /
            summary["Total_Employees"] * 100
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

        st.bar_chart(
            summary.set_index("Department")["Attrition_Rate"]
        )

        # AI Analysis
        if st.button("Generate AI Analysis", type="primary"):

            with st.spinner("Generating complete AI analysis..."):

                # Calculate factor comparisons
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

                available = [
                    col for col in numeric_columns
                    if col in df.columns
                ]

                if available:
                    factors = df.groupby("Attrition")[
                        available
                    ].mean().round(2).to_string()
                else:
                    factors = "No numeric HR factors available."

                department_data = summary.to_string(index=False)

                prompt = f"""
You are an experienced HR data analyst.

Analyze the following verified HR statistics.

OVERALL:
Total employees: {total}
Employees left: {left}
Employees retained: {retained}
Overall attrition rate: {overall_rate:.2f}%

DEPARTMENT STATISTICS:
{department_data}

EMPLOYEE FACTOR COMPARISON:
{factors}

Prepare a COMPLETE leadership report with these sections:

1. Executive Summary
2. Department with Highest Attrition
3. Department-wise Attrition Findings
4. Potential Reasons for Attrition
5. Employee Retention Risks
6. Recommendations for HR Management
7. Final Conclusion

IMPORTANT:
- Include exact employee counts and percentages.
- Identify both the highest number of leavers and highest attrition rate.
- Explain the difference between these two measurements.
- Use only the supplied statistics.
- Do not invent figures.
- Clearly distinguish observed patterns from possible causes.
- Complete every section.
- Never end a sentence or paragraph halfway.
"""

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a professional HR analytics "
                                "consultant. Generate complete, "
                                "accurate and evidence-based reports."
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

                result = response.choices[0].message.content

                st.subheader("AI Attrition Analysis")

                if result:
                    st.markdown(result)

                    if response.choices[0].finish_reason == "length":
                        st.warning(
                            "The response reached its token limit. "
                            "Please generate the report again."
                        )
                    else:
                        st.success("Analysis completed successfully!")

                    st.download_button(
                        "Download AI Report",
                        data=result,
                        file_name="HR_Attrition_Report.txt",
                        mime="text/plain"
                    )
                else:
                    st.error("AI returned an empty response.")

    except Exception as e:
        st.error(f"Error: {e}")
