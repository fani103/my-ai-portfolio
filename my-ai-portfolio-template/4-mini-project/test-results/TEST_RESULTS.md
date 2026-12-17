
# HR Attrition Insight Generator – Test Results

## 1. Project Information

| Detail | Description |
|---|---|
| Project Name | HR Attrition Insight Generator |
| Developer | Boya Faneesh |
| Institution | Sathyabama Institute of Science and Technology |
| Framework | Streamlit |
| Programming Language | Python |
| Data Processing | Pandas |
| AI Integration | Groq AI |
| Dataset | hr_attrition_100_employees.csv |
| Dataset Records | 100 Employees |
| Deployment | https://hr-attrition-chatbot.streamlit.app/ |

---

## 2. Testing Objective

The objective of testing is to verify that the HR Attrition Insight Generator can:

- Launch successfully.
- Accept employee data in CSV format.
- Display uploaded employee records.
- Calculate overall employee statistics.
- Perform department-wise attrition analysis.
- Display attrition charts.
- Generate AI-powered HR insights and recommendations.

---

## 3. Test Environment

| Component | Details |
|---|---|
| Application Type | Web Application |
| Framework | Streamlit |
| Language | Python |
| Data Analysis | Pandas |
| AI Service | Groq AI |
| Input Format | CSV |
| Dataset Size | 100 employee records |
| Testing Method | Manual Functional Testing |

---

## 4. Test Cases and Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Launch application | Application loads successfully | Application opened successfully | PASS |
| TC02 | Upload employee CSV | Dataset uploads successfully | Dataset uploaded successfully | PASS |
| TC03 | Display employee records | Employee records are displayed | Employee dataset displayed | PASS |
| TC04 | Calculate employee statistics | Employee statistics are calculated | 100 employees and 43 leavers displayed | PASS |
| TC05 | Department-wise attrition | Department attrition is calculated | Six departments analyzed | PASS |
| TC06 | Display attrition chart | Department-wise chart is displayed | Attrition chart displayed | PASS |
| TC07 | Generate AI analysis | AI-powered HR report is generated | HR leadership report generated | PASS |

---

## 5. Actual Testing Results

### 5.1 Overall Employee Statistics

| Metric | Actual Result |
|---|---:|
| Total Employees | 100 |
| Employees Left | 43 |
| Employees Retained | 57 |
| Attrition Rate | 43.00% |
| Retention Rate | 57.00% |

### 5.2 Department-wise Attrition

| Department | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Sales | 26 | 13 | 50.00% |
| IT | 17 | 8 | 47.06% |
| Human Resources | 7 | 3 | 42.86% |
| Finance | 17 | 7 | 41.18% |
| Research & Development | 27 | 10 | 37.04% |
| Operations | 6 | 2 | 33.33% |

### 5.3 Key Findings

- Sales recorded the highest attrition rate at 50%.
- Sales had the highest number of employees leaving (13).
- IT recorded the second-highest attrition rate at 47.06%.
- Overall employee attrition was 43%.
- Job satisfaction and manager ratings were lower among employees who left in the generated analysis.

---

## 6. AI-Powered HR Analysis Results

The application successfully generated an HR Leadership Report containing the following sections:

1. Executive Summary
2. Department with Highest Attrition
3. Department-wise Attrition Findings
4. Employee Factor Analysis
5. Potential Reasons for Attrition
6. Employee Retention Risks
7. Recommendations for HR Management
8. Suggested Implementation Timeline

### AI-Generated Recommendations

The report suggested:

- Improving exit interview processes.
- Providing manager development programs.
- Improving career path transparency.
- Introducing targeted retention initiatives.
- Conducting employee engagement surveys.
- Aligning learning and development with career progression.
- Improving work-life balance.
- Exploring predictive analytics for retention.
- Strengthening succession planning.

These are AI-generated suggestions and should be reviewed by HR professionals before implementation.

---

## 7. Screenshot Evidence

The following screenshots document the application's actual execution and generated output.

### Result 1 – Application Launch and Dataset Upload

![Application Launch and Dataset Upload](Result%201.png)

**Observation:** The application opened successfully, accepted the employee CSV file, and displayed a successful upload message and employee dataset.

### Result 2 – Overall Employee Statistics

![Overall Employee Statistics](Result%202.png)

**Observation:** Displayed total employees, employees who left, overall attrition rate, department-wise statistics, and the attrition chart.

### Result 3 – AI Analysis and Executive Summary

![AI Analysis and Executive Summary](Result%203.png)

**Observation:** Generated the HR Leadership Report and executive summary using the uploaded employee dataset.

### Result 4 – Departmental Highlights

![Departmental Highlights](Result%204.png)

**Observation:** Displayed departmental highlights, employee counts, attrition rates, and employee-factor comparisons.

### Result 5 – Department-wise Attrition Findings

![Department-wise Attrition Findings](Result%205.png)

**Observation:** Displayed the department with the highest attrition, department-wise findings, and key takeaways.

### Result 6 – Employee Factor Analysis

![Employee Factor Analysis](Result%206.png)

**Observation:** Compared employee factors such as age, tenure, monthly income, job satisfaction, work-life balance, training hours, and manager ratings.

### Result 7 – Potential Reasons and Retention Risks

![Potential Reasons and Retention Risks](Result%207.png)

**Observation:** Displayed potential reasons for attrition and employee retention risks based on observed statistical patterns.

### Result 8 – HR Management Recommendations

![HR Management Recommendations](Result%208.png)

**Observation:** Displayed HR management recommendations, suggested actions, rationale, expected impact, and implementation timeline.

---

## 8. Testing Summary

| Metric | Result |
|---|---:|
| Total Documented Test Cases | 7 |
| Passed | 7 |
| Failed | 0 |
| Additional Edge Cases Tested | Not yet tested |
| Screenshot Evidence | 8 Images |

**Testing outcome:** All seven documented functional test scenarios were successful in the captured application session.

---

## 9. Limitations and Observations

The following areas require additional testing:

- Invalid CSV file upload handling.
- Missing or incorrect CSV columns.
- Empty dataset handling.
- Missing values and duplicate employee records.
- AI service failures or unavailable API responses.
- Large dataset processing.
- AI report length and response truncation.

The AI-generated explanations and recommendations are based on observed data patterns. They do not independently establish the causes of employee attrition.

---

## 10. Conclusion

The HR Attrition Insight Generator successfully processed the uploaded employee dataset and demonstrated its main functionalities.

The application successfully:

- Accepted and displayed employee CSV data.
- Calculated overall employee statistics.
- Performed department-wise attrition analysis.
- Displayed attrition charts.
- Generated an AI-powered HR leadership report.
- Presented potential retention risks and HR recommendations.

The eight screenshots provide visual evidence of the application's main workflow and generated analysis.

Additional testing is recommended to verify invalid inputs, missing data, error handling, and edge cases.

---

**Prepared by:** Boya Faneesh  
**Institution:** Sathyabama Institute of Science and Technology  
**Project:** HR Attrition Insight Generator
