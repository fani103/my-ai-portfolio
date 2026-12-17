# Slide Outline Sample: HR Attrition Insight Generator

This outline matches my presentation file `HR_Attrition_Insight_Generator_Presentation.pptx` (10 slides).

**Prompt used:**
> Create a 10-slide outline to present my HR Attrition Insight Generator (Python, Streamlit, Pandas, Groq) as part of my AI portfolio. Each slide needs a title and short bullets. Include a bug fix slide, a limitations and responsible use slide, and end with a conclusion and demo slide.

## AI-Generated Outline

**Slide 1: Title**
- HR Attrition Insight Generator
- AI-assisted employee attrition analysis
- Boya Faneesh
- B.E. Computer Science and Engineering | Sathyabama Institute of Science and Technology

**Slide 2: The Problem**
- Employee attrition is an important workforce metric
- HR teams need a clear view of overall and department-level exits
- A structured first-pass analysis can help organize further investigation

**Slide 3: Project Objectives**
- Upload employee data in CSV format
- Calculate overall and department-wise attrition statistics
- Compare available numeric HR factors for employees who left and stayed
- Generate a structured AI-assisted leadership report

**Slide 4: Application Workflow**
1. Upload employee CSV
2. Validate required columns and attrition labels
3. Calculate descriptive statistics with Pandas
4. Display KPIs, department table and chart
5. Send aggregate findings to Groq when requested
6. Display and download the generated report

**Slide 5: Dashboard and Analysis**
- Total employees, employees left and attrition rate are shown as KPIs
- Department-level attrition rates are calculated and sorted
- The app highlights the department with the highest rate and the department with the highest number of leavers
- These are different measures and should not be confused

**Slide 6: Technology Stack**
- Python: application logic
- Streamlit: interactive web application
- Pandas: CSV processing and statistical summaries
- Groq Python SDK: model API integration
- Model configured in the source: openai/gpt-oss-120b

**Slide 7: AI-Assisted Report**
- The user starts report generation with a button
- The app sends overall statistics, department summaries and available numeric-factor comparisons
- The prompt requests an executive summary, findings, potential reasons, risks, recommendations and a conclusion
- The report is displayed and offered as a downloadable text file

**Slide 8: Bug Fix and Verification**
- Issue: CSV headers with extra leading or trailing spaces were treated as missing required columns
- Cause: the original validation compared exact column names without trimming whitespace
- Fix: `df.columns = df.columns.astype(str).str.strip()` before validation (`normalize_headers()` in `data_utils.py`)
- Verification: a regression test (`test_data_utils.py`) checks that a CSV with padded headers is accepted
- Second fix: columns with the same value in every row (for example income) are skipped, with a warning

**Slide 9: Limitations and Responsible Use**
- This is descriptive analysis, not a machine-learning prediction system
- Statistical differences do not prove the causes of employee attrition
- AI-generated explanations require human review
- Use synthetic or properly authorized data and do not expose confidential employee information

**Slide 10: Conclusion and Demo**
- The project combines data processing, interactive visualization and AI-assisted reporting
- Live demo: https://hr-attrition-chatbot.streamlit.app/
- GitHub: https://github.com/fani103/my-ai-portfolio
- Future work: richer visualizations and validated predictive models
