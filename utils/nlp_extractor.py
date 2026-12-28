# utils/nlp_extractor.py
import re
from pypdf import PdfReader
from data.job_database import JOB_DATABASE

def extract_text_from_pdf(uploaded_file) -> str:
    """Extract raw text from an uploaded PDF resume."""
    reader = PdfReader(uploaded_file)
    extracted_text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            extracted_text += content + "\n"
    return extracted_text

def extract_candidate_skills(text: str):
    """Keyword-based NLP extraction for technical and soft skills."""
    normalized_text = " " + text.lower() + " "
    # Replace common punctuation with spaces for clean boundary matching
    cleaned_text = re.sub(r'[,;:\(\)\{\}\[\]\n\r]', ' ', normalized_text)
    
    extracted_tech = set()
    extracted_soft = set()
    
    for role_data in JOB_DATABASE.values():
        for tech in role_data["technical_skills"].keys():
            # Use regex word boundaries for precise matching
            pattern = r'(?:\b|\s)' + re.escape(tech) + r'(?:\b|\s)'
            if re.search(pattern, cleaned_text):
                extracted_tech.add(tech)
        for soft in role_data["soft_skills"].keys():
            pattern = r'(?:\b|\s)' + re.escape(soft) + r'(?:\b|\s)'
            if re.search(pattern, cleaned_text):
                extracted_soft.add(soft)
                
    return list(extracted_tech), list(extracted_soft)