import os

import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv

# Load environment variables from .env for any optional API integrations.
load_dotenv()
API_KEY = os.getenv("API_KEY")


# ==========================================
# PHASE 1: DOCUMENT INGESTION & EXTRACTION
# ==========================================
def extract_text_from_pdf(pdf_path: str) -> str:
    """Read a PDF from disk and extract text from all readable pages.

    Args:
        pdf_path: Relative or absolute path to the PDF file.

    Returns:
        str: Combined plain text extracted from the document. Returns an empty
        string when extraction fails.
    """
    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "
            return text.strip()
    except Exception as e:
        print(f"System Error reading document {pdf_path}: {e}")
        return ""


# ==========================================
# PHASE 2: NLP VECTORIZATION & INFERENCE ENGINE
# ==========================================
def screen_resumes(job_description: str, resume_folder: str) -> list[tuple[str, float]]:
    """Score and rank PDF resumes against a target job description.

    Args:
        job_description: The role requirements text to compare against resumes.
        resume_folder: Directory containing candidate PDF resumes.

    Returns:
        list[tuple[str, float]]: A descending, score-sorted list of
        `(resume_filename, match_percentage)` tuples.
    """
    resumes = []
    resume_names = []

    # 1. Systematically scan the target directory for applicant files
    print("Initiating automated applicant screening sequence...\n")
    for filename in os.listdir(resume_folder):
        if filename.endswith(".pdf"):
            file_path = os.path.join(resume_folder, filename)
            extracted_text = extract_text_from_pdf(file_path)

            # Append valid text and track the corresponding filename
            if extracted_text:
                resumes.append(extracted_text)
                resume_names.append(filename)

    if not resumes:
        print("Execution Halted: No readable PDF resumes found in the target directory.")
        return []

    # 2. Anchor the Job Description at Index 0 for mathematical comparison
    documents = [job_description] + resumes

    # 3. Transform unstructured text into TF-IDF numerical vectors
    vectorizer = TfidfVectorizer(stop_words="english")
    count_matrix = vectorizer.fit_transform(documents)

    # 4. Calculate Cosine Similarity
    match_scores = cosine_similarity(count_matrix[0:1], count_matrix[1:]).flatten()

    # 5. Format output data and rank candidates
    results: list[tuple[str, float]] = []
    for i, resume_name in enumerate(resume_names):
        match_percentage = round(match_scores[i] * 100, 2)
        results.append((resume_name, match_percentage))

    results.sort(key=lambda x: x[1], reverse=True)

    # Output generation
    print("--- AUTOMATED SCREENING RESULTS ---")
    for rank, (name, score) in enumerate(results, start=1):
        print(f"Rank {rank}: {name} - Algorithmic Match: {score}%")

    return results


# ==========================================
# PHASE 3: EXECUTION & DEPLOYMENT
# ==========================================
if __name__ == "__main__":
    # Define the target parameters required for the position
    job_description = """
    We are looking for a highly motivated Electrical and Electronics Engineer.
    The ideal candidate should have strong knowledge in power systems, circuit design,
    and power electronics. Experience with MATLAB, Simulink, and microcontroller
    programming is highly preferred. Understanding of renewable energy systems and
    hardware calibration is a plus.
    """

    # Define the dynamic local database directory
    resume_directory = "./resumes"

    # Directory initialization and safety check
    if not os.path.exists(resume_directory):
        os.makedirs(resume_directory)
        print(f"System Alert: Created initialization folder '{resume_directory}'.")
        print("Action Required: Please migrate PDF resumes into this directory and execute the script again.")
    else:
        screen_resumes(job_description, resume_directory)
