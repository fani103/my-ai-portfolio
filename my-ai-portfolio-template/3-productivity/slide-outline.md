# Slide Outline Sample: HR Attrition Insight Generator

**Prompt used:**
> Create an 8-slide outline to present my HR Attrition Insight Generator (Python, Streamlit, Pandas, Groq) to my trainers. Give each slide a title and 3 short bullets. Last slide must be lessons learned.

## AI-Generated Outline

**Slide 1: Title**
- HR Attrition Insight Generator
- Boya Faneesh | SIST Phase 3, Generative AI Module
- Live demo: hr-attrition-chatbot.streamlit.app

**Slide 2: The Problem**
- HR teams need to understand why employees leave
- Reading spreadsheets by hand is slow
- Goal: turn raw data into a clear leadership report

**Slide 3: The Solution**
- Upload an employee CSV
- App calculates attrition statistics
- Groq AI writes an 8-section HR report

**Slide 4: Tech Stack**
- Python and Pandas for analysis
- Streamlit for the web interface
- Groq API with GPT-OSS 120B for the report

**Slide 5: How It Works**
- Validate the CSV (Department and Attrition columns)
- Compute overall and department-wise attrition rates
- Compare leavers vs stayers, then send the numbers to the AI

**Slide 6: Prompt Design**
- Role: experienced HR data analyst
- Rules: use only supplied statistics, do not invent figures, correlation is not causation
- Fixed 8-section report structure

**Slide 7: Bug Found and Fixed**
- Income column was identical for all 100 employees
- Fix: skip constant columns and warn the user
- Tested with `bug_demo.py` (before and after)

**Slide 8: Lessons Learned**
- Check data quality before trusting AI output
- Specific prompts give better reports
- Next: realistic sample data and attrition prediction
