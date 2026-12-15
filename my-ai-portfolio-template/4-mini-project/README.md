# 📊 HR Attrition Insight Generator

### Transform Employee Data into Actionable HR Insights with AI

An AI-powered HR analytics application built using **Python, Streamlit, Pandas, and Groq API**. Analyze employee attrition, compare department-level trends, explore potential contributing factors, and generate AI-powered leadership reports.

<p align="center">

  **🚀 Live Demo:** [HR Attrition Insight Generator](https://hr-attrition-chatbot.streamlit.app/)

</p>

---

## 🚀 Project Overview

Employee attrition is a major challenge for organizations. Understanding employee turnover patterns helps HR teams identify retention risks and make better workforce decisions.

The **HR Attrition Insight Generator** allows users to upload employee datasets in CSV format and automatically generates:

- Overall employee attrition statistics.
- Department-wise attrition comparisons.
- Employee factor analysis.
- AI-powered HR insights.
- Professional leadership briefings.
- Downloadable analysis reports.

The application combines statistical analysis with generative AI to transform raw employee data into meaningful HR insights.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📁 CSV Upload | Upload employee datasets in CSV format |
| 👥 Data Preview | View uploaded employee records |
| 📊 Analytics Dashboard | Display employee statistics and KPIs |
| 🏢 Department Analysis | Compare attrition across departments |
| 📈 Attrition Calculation | Calculate overall and departmental attrition rates |
| 🔍 Factor Comparison | Compare HR metrics between employees who left and stayed |
| 🤖 AI-Powered Insights | Generate AI-based HR analysis using Groq |
| 📝 Leadership Report | Generate structured management briefings |
| 📥 Report Download | Download generated reports as text files |

---

## 🖥️ Application Preview

**Live Application:** [Open HR Attrition Insight Generator](https://hr-attrition-chatbot.streamlit.app/)

Upload an employee CSV dataset to explore attrition statistics and generate an AI-powered HR report.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| Groq API | AI-powered report generation |
| GPT-OSS 120B | Large language model |
| python-dotenv | Local environment variable management |

---

## 🏗️ Application Workflow

```text
       Employee CSV Dataset
                |
                ▼
          File Upload
                |
                ▼
        Pandas Processing
                |
                ▼
       Data Validation
                |
                ▼
       Attrition Analysis
                |
                ▼
     Department Comparison
                |
                ▼
        Employee Factor
           Analysis
                |
                ▼
             Groq AI
                |
                ▼
      AI-Generated Insights
                |
                ▼
       Leadership Briefing
                |
                ▼
         Download Report
```

---

## 📂 Project Structure

```text
HR-Attrition-Insight-Generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
└── hr_attrition_100_employees.csv
```

**Note:** The actual `.env` file containing your API key must remain local and must never be uploaded to GitHub.

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/fani103/HR-Attrition-Insight-Generator.git
```

### 2. Navigate to the Project Directory

```bash
cd HR-Attrition-Insight-Generator
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv .groqenv
```

Activate on Windows:

```bash
.groqenv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Groq API

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Get your API key:

[Groq Console – API Keys](https://console.groq.com/keys)

**Security:** Never upload your `.env` file or expose your API key publicly.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the application:

```text
http://localhost:8501
```

---

## 📊 Sample Dataset

The project includes a sample dataset containing **100 synthetic employee records**.

### Dataset Attributes

| Column | Description |
|---|---|
| Employee_ID | Unique employee identifier |
| Department | Employee department |
| Job_Role | Employee job position |
| Age | Employee age |
| Tenure_Years | Years of employment |
| Monthly_Income_INR | Monthly income in INR |
| Overtime | Overtime status |
| Job_Satisfaction_1_to_4 | Job satisfaction rating |
| Work_Life_Balance_1_to_4 | Work-life balance rating |
| Years_Since_Last_Promotion | Time since last promotion |
| Distance_From_Home_KM | Distance from workplace |
| Training_Hours_Last_Year | Annual training hours |
| Manager_Rating_1_to_4 | Manager rating |
| Attrition | Employee exit status (Yes/No) |

---

## 🎯 Project Objectives

- Identify departments experiencing high employee attrition.
- Calculate overall and department-wise attrition rates.
- Compare employees who left with employees who remained.
- Examine potential factors associated with employee turnover.
- Generate actionable employee retention recommendations.
- Provide HR management with data-backed insights.

---

## 🔐 Data Privacy and Security

- API keys are managed through environment variables and Streamlit Secrets.
- The `.env` file is excluded from GitHub.
- Uploaded CSV data is processed by the deployed Streamlit application.
- Aggregated HR statistics and employee factor comparisons are sent to Groq for AI analysis.
- API credentials are not intentionally included in AI prompts.

**Important:** Do not upload confidential employee information or personally identifiable information without appropriate authorization and privacy safeguards.

---

## ⚠️ Limitations

- AI-generated explanations represent potential contributing factors, not proven causes.
- Statistical associations do not establish causation.
- Analysis depends on the quality and completeness of uploaded data.
- Sample employee records are synthetic and intended for demonstration.
- The application does not currently provide machine-learning-based attrition predictions.

---

## 🔮 Future Enhancements

- Machine Learning-based attrition prediction.
- Employee attrition risk segmentation.
- Advanced HR analytics dashboard.
- PDF leadership report generation.
- Employee retention recommendation engine.
- Historical attrition trend analysis.
- Interactive visualizations and advanced filtering.

---

## 👨‍💻 Author

**Boya Faneesh**

- GitHub: [@fani103](https://github.com/fani103)
- Project: [HR Attrition Insight Generator](https://github.com/fani103/HR-Attrition-Insight-Generator)
- Live Demo: https://hr-attrition-chatbot.streamlit.app/

---

## ⭐ Support

If you find this project useful, consider giving the repository a star!

**Built with Python, Streamlit, Pandas, and Groq AI.**

