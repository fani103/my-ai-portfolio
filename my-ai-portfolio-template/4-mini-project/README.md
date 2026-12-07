
# 📊 HR Attrition Insight Generator

### Transform Employee Data into Actionable HR Insights with AI

An AI-powered HR analytics application built using **Python, Streamlit, Pandas, and Groq API**. It identifies departments with high employee attrition, analyzes potential contributing factors, and generates AI-powered leadership briefings.

---

## 🚀 Project Overview

Employee attrition is a major challenge for organizations. Understanding why employees leave helps HR teams improve employee retention and make better workforce decisions.

The HR Attrition Insight Generator allows HR teams to upload employee datasets in CSV format and automatically receive data-backed insights and AI-generated recommendations.

## ✨ Features

- 📁 CSV Employee Dataset Upload
- 👥 Employee Data Preview
- 📌 HR Analytics Dashboard
- 🏢 Department-wise Attrition Analysis
- 📊 Attrition Rate Calculation
- 🔍 Employee Factor Comparison
- 🤖 AI-Powered Attrition Insights
- 📝 Leadership Briefing Generation
- 📥 Downloadable Analysis Reports

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Streamlit | Web Application |
| Pandas | Data Processing |
| Groq API | AI Integration |
| GPT-OSS 120B | AI Analysis |
| python-dotenv | Environment Management |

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
  Attrition Analysis
        |
        ▼
 Department Comparison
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

## 📂 Project Structure

```text
HR-Attrition-Insight-Generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
└── hr_attrition_100_employees.csv
```

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/fani103/HR-Attrition-Insight-Generator.git
```

### 2. Navigate to Project

```bash
cd HR-Attrition-Insight-Generator
```

### 3. Create Virtual Environment (Optional)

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

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Get your API key:

https://console.groq.com/keys

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 6. Run Application

```bash
streamlit run app.py
```

Open in your browser:

http://localhost:8501

## 📊 Sample Dataset

The project includes a sample dataset containing **100 synthetic employee records**.

### Dataset Attributes

| Column | Description |
|---|---|
| Employee_ID | Unique Employee ID |
| Department | Employee Department |
| Job_Role | Employee Job Position |
| Age | Employee Age |
| Tenure_Years | Years of Experience |
| Monthly_Income_INR | Monthly Salary |
| Overtime | Overtime Status |
| Job_Satisfaction_1_to_4 | Satisfaction Rating |
| Work_Life_Balance_1_to_4 | Work-Life Balance Rating |
| Years_Since_Last_Promotion | Promotion Gap |
| Distance_From_Home_KM | Distance from Workplace |
| Training_Hours_Last_Year | Annual Training Hours |
| Manager_Rating_1_to_4 | Manager Rating |
| Attrition | Employee Exit Status |

## 🎯 Key Objectives

- Identify departments with high employee attrition.
- Calculate overall and department-wise attrition rates.
- Compare employees who left with employees who stayed.
- Identify potential attrition contributing factors.
- Generate actionable employee retention recommendations.
- Provide leadership with clear, data-backed insights.

## 🔐 Data Privacy

- API keys are stored using environment variables.
- The `.env` file is excluded from GitHub.
- Employee records are processed locally.
- Aggregated statistics are sent to Groq for AI analysis.

## ⚠️ Limitations

- AI-generated explanations indicate potential contributing factors, not proven causes.
- Statistical associations do not establish causation.
- Analysis depends on the quality of uploaded data.
- Sample employee records are synthetic and intended for demonstration.

## 🔮 Future Enhancements

- Machine Learning-based attrition prediction.
- Employee risk segmentation.
- Advanced HR analytics dashboard.
- PDF leadership report generation.
- Employee retention recommendation engine.
- Historical attrition trend analysis.

## 👨‍💻 Author

**Boya Faneesh**

GitHub: [@fani103](https://github.com/fani103)

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with Python, Streamlit, Pandas, and Groq AI.**
