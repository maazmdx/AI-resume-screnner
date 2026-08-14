# 📄 AI Resume Screener

> An intelligent, Streamlit-based web app that uses LLMs to evaluate candidate resumes against a specific job description.

<img width="886" height="480" alt="AI Resume Screener demo" src="https://github.com/user-attachments/assets/38c237e7-92dd-4624-9cc8-a3313c89d4c8" />

**The goal:** Eliminate manual resume screening by parsing PDFs, extracting core competencies, and generating objective match scores based on custom job requirements.

---

## 🚀 Core Features

- **Automated PDF parsing** — extracts raw text from candidate resumes with high accuracy.
- **Intelligent evaluation** — uses AI to compare candidate experience against custom job descriptions.
- **Structured output** — a clean breakdown of Overview, Match Score (0–100%), Key Strengths, Areas of Concern, and a Final Hiring Verdict.
- **Interactive UI** — built with Streamlit for a fast, responsive web interface.

---

## 🛠️ Tech Stack

- **Language:** Python 3.11+
- **Frontend:** Streamlit
- **Backend & parsing:** PyPDF2 · AI APIs (Gemini / OpenAI)
- **Environment management:** python-dotenv

---

## 📂 Project Layout

```text
.
├── app.py                   # Streamlit frontend UI and application state
├── resume_screener.py       # Backend AI logic and PDF parsing pipeline
├── resumes/                 # Sample PDF resumes for local testing
├── .env.example             # Environment variables template
├── requirements.txt         # Dependency manifest
└── README.md                # Project documentation
```

## 💻 Local Setup & Execution

**1. Clone the repository**

```bash
git clone https://github.com/maazmdx/AI-resume-screnner.git
cd AI-resume-screnner
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the root directory and add your AI API key:

```
API_KEY=your_api_key_here
```

**5. Run the Streamlit app**

```bash
streamlit run app.py
```

The app will open in your browser at http://localhost:8501.

---

## 🔒 Security Notes

- The `venv/` directory and `.env` files are ignored via `.gitignore` to prevent credential leaks.
- Never commit your raw API keys to version control.
