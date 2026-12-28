# app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import base64
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data.job_database import JOB_DATABASE
from utils.nlp_extractor import extract_text_from_pdf, extract_candidate_skills
from utils.scorer import calculate_resume_quality_score, analyze_skill_gap, calculate_multi_role_rankings

# ==============================================================================
# 🔑 HARDCODED API KEY (PASTE YOUR GEMINI KEY HERE)
# ==============================================================================
import os
import streamlit as st

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

# ==============================================================================
# LOCAL AI MACHINE LEARNING (TF-IDF & Cosine Similarity)
# ==============================================================================
def calculate_ai_semantic_match(resume_text: str, target_role: str):
    role_corpus = {
        "Data Scientist": "python sql machine learning pandas scikit-learn deep learning nlp statistics tensorflow pytorch data analysis modeling algorithms classification regression",
        "Backend Developer": "python java django flask fastapi postgresql mongodb rest api docker git microservices architecture database backend server",
        "Frontend Developer": "javascript typescript react html5 css3 tailwind css redux next.js git ui ux web development components frontend",
        "Cloud / DevOps Engineer": "linux aws docker kubernetes terraform ci cd bash python monitoring cloud infrastructure automation security deployment"
    }
    job_description = role_corpus.get(target_role, "software engineering programming development")
    
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_description])
    
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    semantic_pct = round(float(similarity_score) * 100, 1)
    
    feature_names = vectorizer.get_feature_names_out()
    resume_vector = tfidf_matrix.toarray()[0]
    top_indices = resume_vector.argsort()[-8:][::-1]
    top_features = [{"Keyword": feature_names[i], "Weight": round(resume_vector[i], 3)} for i in top_indices if resume_vector[i] > 0]
    
    return semantic_pct, top_features

# ==============================================================================
# UI CONFIGURATION & CYBER-NAVY THEME
# ==============================================================================
st.set_page_config(page_title="AI-Powered Career and Skill Gap Analyzer", layout="wide", page_icon="ChatGPT Image Sep 24, 2026, 11_53_36 PM.png")

try:
    st.logo("ChatGPT Image Sep 24, 2026, 11_53_36 PM.png")
except Exception:
    pass

# State Management Initialization
if 'analyzed' not in st.session_state:
    st.session_state.analyzed = False
if 'completed_skills' not in st.session_state:
    st.session_state.completed_skills = set()
if 'gap_res' not in st.session_state:
    st.session_state.gap_res = None
if 'quality_res' not in st.session_state:
    st.session_state.quality_res = None
if 'multi_role_df' not in st.session_state:
    st.session_state.multi_role_df = None
if 'ai_semantic_score' not in st.session_state:
    st.session_state.ai_semantic_score = 0.0
if 'top_keywords' not in st.session_state:
    st.session_state.top_keywords = []
if 'job_readiness_score' not in st.session_state:
    st.session_state.job_readiness_score = 0
if 'selected_role' not in st.session_state:
    st.session_state.selected_role = None
if 'lesson_step' not in st.session_state:
    st.session_state.lesson_step = 1
if 'active_skill' not in st.session_state:
    st.session_state.active_skill = None
if 'lesson_content' not in st.session_state:
    st.session_state.lesson_content = ""

st.markdown("""
    <style>
    /* Hide Streamlit's default red tab highlight */
    [data-baseweb="tab-highlight"] {
        display: none !important;
    }

    /* Deep Navy Background matching the logo's core */
    .stApp { background-color: #020813; color: #f8fafc; }
    
    /* Clean sleek cards with a subtle teal border */
    .cool-card {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        border: 1px solid rgba(14, 165, 233, 0.3); 
        border-radius: 16px; 
        padding: 24px; 
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4); 
        margin-bottom: 20px;
    }
    
    /* Metrics using the bright Cyan/Teal from your logo's graph */
    .metric-big {
        font-size: 2.8rem; 
        font-weight: 800; 
        background: linear-gradient(90deg, #0ea5e9, #2dd4bf);
        -webkit-background-clip: text; 
        -webkit-text-fill-color: transparent; 
        margin: 0;
    }
    .metric-title { font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.1em; color: #94a3b8; font-weight: 700; }
    
    /* Badges matching the logo's secondary green/teal color */
    .badge-pill {
        display: inline-block; 
        background: rgba(45, 212, 191, 0.15); 
        color: #2dd4bf;
        border: 1px solid rgba(45, 212, 191, 0.4); 
        padding: 6px 14px; 
        border-radius: 50px; 
        font-weight: 600; 
        font-size: 0.85rem; 
        margin: 4px;
    }
    
    /* Tabs using the rich Purple/Indigo from the logo text */
    .stTabs [data-baseweb="tab-list"] { gap: 12px; background-color: transparent; }
    .stTabs [data-baseweb="tab"] { background-color: #0f172a; border-radius: 10px; padding: 10px 20px; color: #94a3b8; border: 1px solid #1e293b; font-weight: 600; }
    .stTabs [aria-selected="true"] { 
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important; 
        color: white !important; 
        border: none !important; 
    }
    </style>
""", unsafe_allow_html=True)

# ==============================================================================
# SIDEBAR CONTROL DECK
# ==============================================================================
# Render logo as raw HTML to completely destroy the Streamlit fullscreen button
try:
    with open("ChatGPT Image Sep 24, 2026, 11_53_36 PM.png", "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()
    st.sidebar.markdown(
        f'''
        <div style="display: flex; justify-content: center; margin-bottom: 20px;">
            <img src="data:image/png;base64,{encoded_string}" style="max-width: 65%; height: auto; pointer-events: none;">
        </div>
        ''',
        unsafe_allow_html=True
    )
except FileNotFoundError:
    st.sidebar.warning("Logo file missing. Please ensure it is in the same folder.")

st.sidebar.markdown("### 🎛️ Control Panel")
selected_role = st.sidebar.selectbox("🎯 Target Job Role", list(JOB_DATABASE.keys()))
input_mode = st.sidebar.radio("📁 Resume Source", ["Upload Resume (PDF)", "Paste Plain Text"])

resume_text = ""
if input_mode == "Upload Resume (PDF)":
    uploaded_file = st.sidebar.file_uploader("Upload PDF File", type=["pdf"])
    if uploaded_file:
        resume_text = extract_text_from_pdf(uploaded_file)
else:
    resume_text = st.sidebar.text_area("Paste Resume Text", height=200, placeholder="Paste resume content here...")

run_btn = st.sidebar.button("⚡ Run AI Analysis", type="primary", use_container_width=True)

if run_btn:
    if not resume_text.strip():
        st.sidebar.error("Please provide resume text or a PDF.")
    else:
        with st.spinner("Executing ML vectorization and job readiness diagnostics..."):
            cand_tech, cand_soft = extract_candidate_skills(resume_text)
            st.session_state.quality_res = calculate_resume_quality_score(resume_text)
            st.session_state.gap_res = analyze_skill_gap(selected_role, cand_tech, cand_soft)
            st.session_state.multi_role_df = calculate_multi_role_rankings(cand_tech)
            
            semantic_score, keywords = calculate_ai_semantic_match(resume_text, selected_role)
            st.session_state.ai_semantic_score = semantic_score
            st.session_state.top_keywords = keywords
            st.session_state.selected_role = selected_role
            
            st.session_state.job_readiness_score = round(
                (0.40 * st.session_state.gap_res["skill_match_pct"]) + 
                (0.30 * st.session_state.quality_res["quality_score"]) +
                (0.30 * st.session_state.ai_semantic_score), 1
            )
            st.session_state.analyzed = True
            st.session_state.completed_skills = set()

# ==============================================================================
# MAIN CONTAINER
# ==============================================================================
st.markdown("# 🎯 AI-Powered Career and Skill Gap Analyzer")

if not st.session_state.analyzed:
    st.markdown("""
        <div class="cool-card" style="text-align: center; padding: 40px; margin-top: 30px;">
            <h2 style="color: white; margin-bottom: 10px;">Evaluate Your Job Readiness with AI 🚀</h2>
            <p style="color: #94a3b8; font-size: 1.1rem; max-width: 600px; margin: 0 auto 20px auto;">
                Compare your resume against real-world role requirements using TF-IDF vector embeddings, automated skill matching, and our Generative AI Tutor.
            </p>
            <p style="color: #2dd4bf; font-weight: 600;">👈 Upload your resume in the sidebar to initiate analysis.</p>
        </div>
    """, unsafe_allow_html=True)

else:
    gap_res = st.session_state.gap_res
    quality_res = st.session_state.quality_res
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Job Readiness & Inspector", 
        "🧠 Interactive AI Tutor",
        "🗺️ Learning Roadmap", 
        "🤖 AI Mock Interview", 
        "🔥 Progress Tracker"
    ])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"""<div class="cool-card"><div class="metric-title">Job Readiness</div><div class="metric-big">{st.session_state.job_readiness_score}%</div><div style="color: #2dd4bf; font-size: 0.85rem; margin-top: 4px;">Target: {st.session_state.selected_role}</div></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="cool-card"><div class="metric-title">Resume Quality</div><div class="metric-big">{quality_res['quality_score']}</div><div style="color: #8b5cf6; font-size: 0.85rem; margin-top: 4px;">Out of 100 max points</div></div>""", unsafe_allow_html=True)

        col_left, col_right = st.columns([1, 1.2])

        with col_left:
            st.markdown("### ✨ Unlocked Tech Stacks")
            if gap_res["matched_tech"]:
                st.markdown("".join([f'<span class="badge-pill">⚡ {s}</span>' for s in gap_res["matched_tech"]]), unsafe_allow_html=True)
            else:
                st.warning("Zero primary tech stacks recognized.")

            st.markdown("<br>### 🩺 Structural Health Check")
            for crit, passed in quality_res["checks"].items():
                st.write(f"{'🟢' if passed else '❌'} {crit}")

        with col_right:
            st.markdown("### 🚨 Major Skill Gaps (Market Demand)")
            if gap_res["missing_tech"]:
                m_df = pd.DataFrame([{"Skill": s.title(), "Demand Weight": JOB_DATABASE[st.session_state.selected_role]["technical_skills"][s]} for s in gap_res["missing_tech"]])
                fig = px.bar(m_df, x="Demand Weight", y="Skill", orientation="h", color="Demand Weight", color_continuous_scale="Tealgrn")
                fig.update_layout(yaxis=dict(autorange="reversed"), height=280, margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color='white'))
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.success("Great job! You've hit every core technical requirement.")

    with tab2:
        st.markdown("### 🧠 Interactive AI Skill Tutor")
        
        if not gap_res["missing_tech"]:
            st.success("You have no missing skills to learn for this role!")
        else:
            selected_tutor_skill = st.selectbox("Select a missing skill to learn about:", gap_res["missing_tech"])
            
            if st.session_state.active_skill != selected_tutor_skill:
                st.session_state.active_skill = selected_tutor_skill
                st.session_state.lesson_step = 1
                st.session_state.lesson_content = ""

            col1, col2 = st.columns([1, 1])
            with col1:
                start_btn = st.button("Start / Reset Lesson", type="primary", use_container_width=True)
            with col2:
                next_btn = st.button(f"Next Lesson (Level {min(st.session_state.lesson_step + 1, 3)}) ➡️", use_container_width=True)

            if start_btn or next_btn:
                if next_btn and st.session_state.lesson_content == "":
                    st.session_state.lesson_step = 1
                elif next_btn and st.session_state.lesson_step < 3:
                    st.session_state.lesson_step += 1
                elif start_btn:
                    st.session_state.lesson_step = 1

                if GEMINI_API_KEY == "PASTE_YOUR_GEMINI_API_KEY_HERE":
                    st.error("⚠️ Please paste your actual Gemini API key into Line 13 of app.py.")
                else:
                    with st.spinner(f"Synthesizing Level {st.session_state.lesson_step} concepts for {selected_tutor_skill}..."):
                        try:
                            import google.generativeai as genai
                            genai.configure(api_key=GEMINI_API_KEY)
                            model = genai.GenerativeModel('gemini-3.6-flash')
                            
                            if st.session_state.lesson_step == 1:
                                prompt = f"Act as an expert software engineering tutor. Briefly explain the absolute basics of {selected_tutor_skill}, why developers use it, and give a short real-world example like a simple code snippet."
                            elif st.session_state.lesson_step == 2:
                                prompt = f"Act as an expert software engineering tutor. The student now understands the basics of {selected_tutor_skill}. Teach an intermediate concept, best practices, and provide a slightly more advanced architecture or code snippet."
                            else:
                                prompt = f"Act as an expert software engineering tutor. The student is ready for advanced {selected_tutor_skill}. Teach an expert-level concept, common production pitfalls, and present one realistic technical interview question with the expected answer."

                            response = model.generate_content(prompt)
                            st.session_state.lesson_content = response.text
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"API Connection Error: {e}")

            if st.session_state.lesson_content:
                st.markdown("---")
                st.markdown(f"#### 🎓 Level {st.session_state.lesson_step} Lesson: {selected_tutor_skill.upper()}")
                st.markdown(st.session_state.lesson_content)
                if st.session_state.lesson_step == 3:
                    st.success("🎉 You have completed the advanced lesson curriculum for this skill!")

    with tab3:
        st.markdown("### 🗺️ Recommended Roadmap")
        paths = JOB_DATABASE[st.session_state.selected_role].get("learning_paths", {})
        recs = [{"Missing Skill": s.title(), "Recommended Course": paths[s]["course"], "Capstone Project": paths[s]["project"]} for s in gap_res["missing_tech"] if s in paths]
        if recs:
            st.dataframe(pd.DataFrame(recs), use_container_width=True, hide_index=True)
        else:
            st.info("No courses required.")

    with tab4:
        st.markdown("### 🤖 AI Mock Interview Gym")
        if not gap_res["missing_tech"]:
            st.success("No skill gaps detected!")
        else:
            if st.button("Generate Technical Assessment", type="primary"):
                with st.spinner("Synthesizing tailored interview questions..."):
                    for idx, skill in enumerate(gap_res["missing_tech"], 1):
                        st.markdown(f"#### Question #{idx}: Evaluating [{skill.upper()}]")
                        st.write(f"*Describe a real-world scenario where you applied {skill.title()} to solve a production bottleneck.*")
                        with st.expander("💡 View Expected Answer / Evaluator Hint"):
                            st.info(f"Focus on architectural challenges, performance metrics, and tools used for {skill.title()}.")
                        st.markdown("---")

    with tab5:
        st.markdown("### 🔥 Gap Closure Progress Tracker")
        if gap_res["missing_tech"]:
            for skill in gap_res["missing_tech"]:
                checked = st.checkbox(f"Completed training for **{skill.title()}**", value=skill in st.session_state.completed_skills, key=f"genz_track_{skill}")
                if checked: st.session_state.completed_skills.add(skill)
                elif skill in st.session_state.completed_skills: st.session_state.completed_skills.remove(skill)

            ratio = len(st.session_state.completed_skills) / len(gap_res["missing_tech"])
            st.markdown("<br>", unsafe_allow_html=True)
            st.progress(ratio)
            st.markdown(f"**Completion Status: {int(ratio * 100)}%**")
            if ratio == 1.0:
                st.success("🎉 All gaps cleared.")