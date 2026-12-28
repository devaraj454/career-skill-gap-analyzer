# AI-Powered Career and Skill Gap Analyzer

A Streamlit web application that evaluates candidate resumes against target job roles using NLP extraction, TF-IDF vectorization, cosine similarity, and the Google Gemini API.

## Modules
1. **User Input & Control Panel** – Upload a PDF resume or paste plain text and choose a target job role.
2. **ML Diagnostics & Scoring** – Calculates Job Readiness Score and Resume Quality Score using TF-IDF and automated skill matching.
3. **Interactive AI Skill Tutor** – Generates multi-level lessons for missing skills via the Gemini API.
4. **Learning Roadmap** – Maps missing skills to recommended courses and capstone projects.
5. **AI Mock Interview Gym** – Produces tailored technical and behavioral interview questions for weak areas.
6. **Gap Closure Progress Tracker** – Interactive checklist to track completed training milestones.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py