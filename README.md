Markdown
# 📄 AI Resume Screener

> An intelligent, Streamlit-based web application that leverages LLMs to autonomously evaluate candidate resumes against specific job descriptions. 

![app-demo]<img width="886" height="480" alt="Cinnamon-Jul-27-2026_14_51_31pm (online-video-cutter com)" src="https://github.com/user-attachments/assets/38c237e7-92dd-4624-9cc8-a3313c89d4c8" />

**The Goal:** Eliminate manual resume screening by parsing PDFs, extracting core competencies, and generating objective "Match Scores" based on customized job requirements.

---

## 🚀 Core Features

*   **Automated PDF Parsing:** Extracts raw text from candidate resumes with high accuracy.
*   **Intelligent Evaluation:** Uses AI to compare candidate experience directly against custom job descriptions.
*   **Structured Output:** Generates a clean breakdown of the candidate's Overview, Match Score (0-100%), Key Strengths, Areas of Concern, and a Final Hiring Verdict.
*   **Interactive UI:** Built with Streamlit for a fast, responsive, and user-friendly web interface.

---

## 🛠️ Tech Stack

*   **Language:** Python 3.11+
*   **Frontend:** Streamlit
*   **Backend & Parsing:** `PyPDF2` / AI APIs (Gemini / OpenAI)
*   **Environment Management:** `python-dotenv`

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
💻 Local Setup & Execution
1. Clone the repository

Bash
git clone [https://github.com/maazmdx/AI_Resume_Screener.git](https://github.com/maazmdx/AI_Resume_Screener.git)
cd AI_Resume_Screener
2. Create and activate a virtual environment

Bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
3. Install dependencies

Bash
pip install -r requirements.txt
4. Configure environment variables
Create a .env file in the root directory and add your AI API key:

Code snippet
API_KEY=your_api_key_here
5. Run the Streamlit Application

Bash
streamlit run app.py
The application will automatically open in your default web browser at http://localhost:8501.

🔒 Security Notes
The venv/ directory and .env files are explicitly ignored via .gitignore to prevent credential leaks.

Never commit your raw API keys to version control.


***

### 2. Final Repository Settings ("The Polish")

To make this repository look like it belongs to a professional engineer, go to the main page of your `AI_Resume_Screener` repository on GitHub and click the **gear icon (⚙️) next to "About"** on the right sidebar.

**Step 1: Add this exact Description**
> *A Streamlit web application that uses AI to parse resumes, evaluate candidate experience against job descriptions, and generate objective match scores.*

**Step 2: Add these Topics (Tags)**
Type these in one by one and hit enter:
*   `python`
*   `streamlit`
*   `ai`
*   `automation`
*   `resume-parser`

**Step 3: Pin the Repository**
Go back to your main profile (`[github.com/maazmdx](https://github.com/maazmdx)`), click **Customize your pins**, and check the box next to `AI_Resume_Screener`. Now, recruiters will immediately see both your Geopolitical Pipeline and your AI Screener right at the top of your profile.
