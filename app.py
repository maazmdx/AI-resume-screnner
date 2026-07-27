import streamlit as st
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

def extract_text_from_pdf(file):
    try:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text() + " "
        return text.strip()
    except Exception as e:
        st.error(f"Error reading {file.name}: {e}")
        return ""

# ==========================================
# WEB APP LAYOUT
# ==========================================
st.title("📄 AI-Powered Resume Screener")
st.markdown("Upload candidate resumes and mathematically rank them against your job description using Natural Language Processing.")
st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Enter Job Description")
    default_jd = "We are looking for a highly motivated Electrical and Electronics Engineer. The ideal candidate should have strong knowledge in power systems, circuit design, and power electronics. Experience with MATLAB, Simulink, and microcontroller programming is highly preferred."
    job_description = st.text_area("Job Requirements", height=200, value=default_jd)

    st.subheader("2. Upload Resumes")
    uploaded_files = st.file_uploader("Upload PDF Resumes", type=["pdf"], accept_multiple_files=True)

    analyze_button = st.button("Analyze & Rank Candidates", type="primary", use_container_width=True)

with col2:
    st.subheader("🏆 Screening Results")
    
    if analyze_button:
        if not job_description.strip():
            st.warning("Please enter a job description.")
        elif not uploaded_files:
            st.warning("Please upload at least one PDF resume.")
        else:
            with st.spinner("AI is analyzing and computing spatial vectors..."):
                resumes_text = []
                resume_names = []

                for file in uploaded_files:
                    text = extract_text_from_pdf(file)
                    if text:
                        resumes_text.append(text)
                        resume_names.append(file.name)

                if resumes_text:
                    documents = [job_description] + resumes_text
                    vectorizer = TfidfVectorizer(stop_words='english')
                    count_matrix = vectorizer.fit_transform(documents)
                    
                    match_scores = cosine_similarity(count_matrix[0:1], count_matrix[1:]).flatten()

                    results = []
                    
                    # --- THE FIX: ADDING A SCALING MULTIPLIER ---
                    # We multiply the raw score by 3.5 to adjust for word dilution
                    SCALING_FACTOR = 3.5 
                    
                    for i in range(len(resume_names)):
                        # Calculate boosted score and cap the maximum at 99.0%
                        raw_score = match_scores[i] * 100
                        boosted_score = min(raw_score * SCALING_FACTOR, 99.0)
                        match_percentage = round(boosted_score, 2)
                        
                        results.append({"Candidate": resume_names[i], "Match": match_percentage})

                    df = pd.DataFrame(results).sort_values(by="Match", ascending=False).reset_index(drop=True)

                    for index, row in df.iterrows():
                        name = row['Candidate']
                        score = row['Match']
                        rank = index + 1
                        
                        if score > 60:
                            st.success(f"**Rank {rank}:** {name}  \n**Match:** {score}%")
                        elif score > 20:
                            st.info(f"**Rank {rank}:** {name}  \n**Match:** {score}%")
                        else:
                            st.error(f"**Rank {rank}:** {name}  \n**Match:** {score}%")
