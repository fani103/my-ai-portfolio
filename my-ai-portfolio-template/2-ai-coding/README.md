# 2-ai-coding

**Author:** Boya Faneesh | **Course:** Generative AI Module, SIST Phase 3 Technical Training

This folder shows how I use AI for coding: calling AI models from Python code, understanding how a language model reads text, and using AI to find and fix a real bug in my own project.

---

## 1. Folder Contents

| File | Type | What it is |
|------|------|------------|
| `GenAI_foundations (1).ipynb` | Notebook | Tokenizer demo: GPT-2 turns "Generative AI is Amazing" into 5 token IDs |
| `Groq_bot.ipynb` | Notebook | Python code that calls the Groq API (model `openai/gpt-oss-120b`) and prints the answer |
| `bug-fix.md` | Write-up | **Bug found and fixed**: problem, proof, fix, test and lesson |
| `bug_demo.py` | Script | Reproduces the bug (before) and proves the fix (after) |
| `README.md` | Guide | This file |

---

## 2. Notebook 1: GenAI Foundations (Tokenizer)

**Goal:** understand that a language model does not read words. It reads numbers called **tokens**.

**Libraries used:** `transformers` (Hugging Face)

**Code:**
```python
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("gpt2")
text = "Generative AI is Amazing"
ids = tok.encode(text)
print(ids)
```

**Output:**
```
[8645, 876, 9552, 318, 23181]
```

**What happens, step by step**

| Step | Code | Meaning |
|------|------|---------|
| 1 | `AutoTokenizer.from_pretrained("gpt2")` | Loads the tokenizer of the GPT-2 model |
| 2 | `text = "Generative AI is Amazing"` | The sentence to convert |
| 3 | `tok.encode(text)` | Splits the text into pieces and replaces each piece with its ID number |
| 4 | `print(ids)` | Shows 5 token IDs for this sentence |

**What I learned**
- Text is split into small pieces (tokens), and each piece has a fixed ID in the model's vocabulary.
- The number of tokens is not the same as the number of words, and token counts affect limits and cost when using AI APIs.

---

## 3. Notebook 2: Groq Chatbot (API Call)

**Goal:** call a large language model from my own Python code instead of using a chat website.

**Libraries used:** `groq`, `google.colab` (to read the secret key)

**How the code works**

| Step | Code | Meaning |
|------|------|---------|
| 1 | `userdata.get("GROQ_API_KEY")` | Reads my API key from Colab Secrets, so the key is not written in the code |
| 2 | `!pip install groq` | Installs the Groq Python library |
| 3 | `from groq import Groq` | Imports the client |
| 4 | `client = Groq(api_key=key)` | Creates a connection using my key |
| 5 | `client.chat.completions.create(...)` | Sends my question with `model="openai/gpt-oss-120b"` |
| 6 | `print(chat_completion.choices[0].message.content)` | Prints the model's answer |

**Question sent to the model:** "Explain the importance of fast language models"

**Result:** the model returned a formatted explanation (headings and a table) about why speed matters for language models, such as user experience and cost.

**What I learned**
- An AI call is a request with a `model` name and a list of `messages` (each has a `role` and `content`).
- The answer is inside `choices[0].message.content`.
- API keys must stay secret (Colab Secrets or a `.env` file), never inside code uploaded to GitHub.

---

## 4. Bug Found and Fixed

**Where:** my mini-project `4-mini-project/app.py` (HR Attrition Insight Generator)

**Bug in one line:** the `Monthly_Income_INR` column has the same value (11,000,000) in all 100 employees, but the app still sent it to the AI as a factor that explains attrition.

| Item | Details |
|------|---------|
| Problem | A column with one repeated value cannot explain who leaves, but the AI report treated it as a factor |
| Proof | `nunique()` showed 1 unique value for income, while other columns had 4 to 35 |
| Fix | The app now skips any column with one repeated value and shows a warning to the user |
| Test | `python bug_demo.py` prints BEFORE and AFTER and ends with "Test passed" |
| Full details | See [bug-fix.md](bug-fix.md) |

---

## 5. How to Run Everything

### Notebooks (Google Colab)
1. Open the `.ipynb` file in Google Colab (upload it or open it from GitHub).
2. For `Groq_bot.ipynb`: click the key icon in the left bar, add a secret named `GROQ_API_KEY` with your key from console.groq.com/keys, and turn on notebook access.
3. Run the cells from top to bottom (`Shift + Enter`).
4. For `GenAI_foundations (1).ipynb`, run it in Colab where `transformers` is available. If it is missing, run `!pip install transformers` first.

### Bug demo (on your computer)
```bash
cd my-ai-portfolio-template/2-ai-coding
pip install pandas
python bug_demo.py
```
The script reads `../4-mini-project/hr_attrition_100_employees.csv`, so keep the folder structure unchanged.

---

## 6. Troubleshooting

| Problem | Solution |
|---------|----------|
| `GROQ_API_KEY` not found in Colab | Add the secret in Colab and enable notebook access |
| `ModuleNotFoundError: groq` or `transformers` | Run `!pip install groq` or `!pip install transformers` |
| `FileNotFoundError` in `bug_demo.py` | Run it from the `2-ai-coding` folder and check the CSV is in `4-mini-project` |
| `ModuleNotFoundError: pandas` | Run `pip install pandas` |

---

## 7. Skills Shown in This Folder

- Calling an LLM through an API (Groq)
- Understanding tokenization and token IDs
- Keeping API keys secret
- Checking data quality before trusting AI output
- Finding a bug with AI help, reproducing it with a test, and fixing it
- Explaining code and results in writing

## 8. Tools Used
Python, Pandas, Hugging Face Transformers, Groq API, Google Colab, Streamlit, VS Code, Claude (code review).
