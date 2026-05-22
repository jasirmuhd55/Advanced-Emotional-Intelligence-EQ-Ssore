# 🧠 Advanced EQ Assessment System

An AI-powered **Emotional Intelligence (EQ) Assessment** web application built with **FastAPI** and **HuggingFace Transformers**. The system evaluates a user's emotional intelligence across 5 key dimensions using NLP sentiment analysis and generates a personalized visual chart of their results.

---

## 📌 Project Overview

This application presents users with a **profession-specific scenario** and asks them 5 targeted open-ended questions. Their responses are analyzed using a pre-trained **DistilBERT** sentiment model to compute EQ scores across multiple emotional competency categories. Results are displayed with a bar chart visualization.

---

## 🚀 Features

- **Personalized Scenarios** – Scenarios are tailored based on the user's profession (Engineer, Teacher, Doctor, Developer, etc.) and age group.
- **5-Dimension EQ Scoring** – Measures emotional intelligence across:
  - 🔍 Self-Awareness
  - 🤝 Empathy
  - ⚡ Conflict Resolution
  - 💪 Resilience
  - 🎯 Motivation
- **AI-Powered Analysis** – Uses `distilbert-base-uncased-finetuned-sst-2-english` from HuggingFace for NLP sentiment analysis.
- **Demographic Adjustments** – Scores are slightly adjusted based on gender and age context (e.g., empathy boost for females, resilience boost for seniors).
- **Answer Validation** – Rejects low-quality or too-short answers (minimum 15 words).
- **Visual Chart** – Generates and displays a horizontal bar chart comparing EQ category scores.
- **Fast & Lightweight** – Built on FastAPI with Jinja2 templates for quick server-side rendering.

---

## 🗂️ Project Structure

```
eq_test_assessment/
│
├── app.py              # Main FastAPI application (routes & endpoints)
├── eq_engine.py        # Core EQ logic: AI model, scoring, chart generation
├── requirements.txt    # Python dependencies
│
├── templates/          # Jinja2 HTML templates
│   ├── index.html      # Home page – user info form
│   ├── questions.html  # Assessment questions page
│   └── result.html     # Results display page
│
└── charts/             # Auto-generated EQ result charts (PNG files)
```

---

## 🛠️ Tech Stack

| Layer        | Technology                                          |
|--------------|-----------------------------------------------------|
| Backend      | Python, FastAPI, Uvicorn                            |
| AI / NLP     | HuggingFace Transformers, DistilBERT (SST-2)        |
| Templating   | Jinja2                                              |
| Visualization| Matplotlib                                          |
| Frontend     | HTML5, Jinja2 Templates                             |
| Data         | NumPy                                               |

---

## ⚙️ Installation & Setup

### 1. Clone or download the project

```bash
git clone <repo-url>
cd eq_test_assessment
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** The first run will automatically download the DistilBERT model (~260 MB) from HuggingFace.

### 4. Run the application

```bash
uvicorn app:app --reload
```

### 5. Open in your browser

```
http://127.0.0.1:8000
```

---

## 📋 How It Works

```
User Input (Name, Age, Gender, Profession)
        ↓
Personalized Scenario Generated
        ↓
5 Open-Ended EQ Questions Presented
        ↓
User Submits Text Answers (min. 15 words each)
        ↓
DistilBERT Sentiment Analysis runs on each answer
        ↓
EQ Scores Calculated (with demographic adjustments)
        ↓
Overall EQ Level Determined (High / Average / Low)
        ↓
Bar Chart Generated & Results Displayed
```

---

## 📊 EQ Scoring Logic

Each answer is passed through the DistilBERT model. The model returns:
- **Sentiment**: `POSITIVE` or `NEGATIVE`
- **Confidence Score**: 0.0 – 1.0

The **intensity score** (0–100) is computed as:
- If POSITIVE: `score × 100`
- If NEGATIVE: `(1 - score) × 100`

### Demographic Adjustments
| Condition                     | Adjustment                |
|-------------------------------|---------------------------|
| Gender = Female, Empathy      | +6% (capped at 100)       |
| Age > 40, Resilience          | +8% (capped at 100)       |
| Age < 25, Motivation          | +10% (capped at 100)      |

### EQ Levels
| Overall Score | Level             |
|---------------|-------------------|
| ≥ 75          | 🟢 HIGH EQ        |
| 50 – 74       | 🟡 AVERAGE EQ     |
| < 50          | 🔴 LOW EQ         |

---

## 🌐 API Endpoints

| Method | Endpoint   | Description                          |
|--------|------------|--------------------------------------|
| GET    | `/`        | Home page – user info form           |
| POST   | `/start`   | Generate scenario & display questions |
| POST   | `/submit`  | Submit answers, analyze & show results|

---

## 📦 Dependencies

```
fastapi
uvicorn
jinja2
python-multipart
transformers
torch
matplotlib
numpy
```

---

## 👤 Author

**Muhammad Jasir V**  
AI & Software Developer  

---

## 📝 License

This project is for educational and assessment purposes.
"# Advanced-Emotional-Intelligence-EQ-Ssore" 
