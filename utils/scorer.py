# utils/scorer.py
import re
import pandas as pd
from data.job_database import JOB_DATABASE, ACTION_VERBS

def calculate_resume_quality_score(text: str) -> dict:
    """Evaluates resume completeness, sections, contact details, and impact verbs."""
    text_lower = text.lower()
    checks = {}
    score = 0
    
    # 1. Contact Information Check
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    has_email = bool(re.search(email_pattern, text))
    has_phone = bool(re.search(phone_pattern, text))
    
    checks["Contact Details (Email & Phone)"] = has_email and has_phone
    if has_email: score += 10
    if has_phone: score += 10
    
    # 2. Key Sections Present
    sections = {
        "Experience / Projects": any(k in text_lower for k in ["experience", "projects", "work history"]),
        "Education": "education" in text_lower or "degree" in text_lower or "b.tech" in text_lower,
        "Skills Section": "skills" in text_lower or "technical skills" in text_lower
    }
    for sec_name, present in sections.items():
        checks[f"Section: {sec_name}"] = present
        if present: score += 15
        
    # 3. Measurable Impact & Action Verbs
    found_verbs = [verb for verb in ACTION_VERBS if re.search(r'\b' + verb + r'\b', text_lower)]
    has_metrics = bool(re.search(r'\d+%', text)) or bool(re.search(r'\$\d+', text)) or bool(re.search(r'\d+\s*(x|times|users|requests|ms)', text_lower))
    
    checks["Action Verbs Usage"] = len(found_verbs) >= 3
    checks["Quantifiable Metrics (% or numbers)"] = has_metrics
    
    if len(found_verbs) >= 3: score += 15
    elif len(found_verbs) >= 1: score += 5
    if has_metrics: score += 20
    
    return {"quality_score": min(score, 100), "checks": checks, "verbs_found": found_verbs}

def analyze_skill_gap(target_role: str, candidate_tech: list, candidate_soft: list):
    """Compares candidate skills against role requirements and ranks gaps by market demand."""
    role_info = JOB_DATABASE[target_role]
    required_tech = role_info["technical_skills"]
    required_soft = role_info["soft_skills"]
    
    matched_tech = [s for s in required_tech if s in candidate_tech]
    missing_tech = [s for s in required_tech if s not in candidate_tech]
    
    matched_soft = [s for s in required_soft if s in candidate_soft]
    missing_soft = [s for s in required_soft if s not in candidate_soft]
    
    # Calculate weighted skill match %
    total_tech_weight = sum(required_tech.values())
    earned_tech_weight = sum(required_tech[s] for s in matched_tech)
    skill_match_pct = round((earned_tech_weight / total_tech_weight) * 100, 1) if total_tech_weight > 0 else 0
    
    # Rank missing skills by market demand
    ranked_missing_tech = sorted(missing_tech, key=lambda s: required_tech[s], reverse=True)
    
    return {
        "skill_match_pct": skill_match_pct,
        "matched_tech": matched_tech,
        "missing_tech": ranked_missing_tech,
        "matched_soft": matched_soft,
        "missing_soft": missing_soft
    }

def calculate_multi_role_rankings(candidate_tech: list) -> pd.DataFrame:
    """Computes fit percentage across all roles in the database."""
    rankings = []
    for role_name, role_data in JOB_DATABASE.items():
        req_tech = role_data["technical_skills"]
        total_w = sum(req_tech.values())
        matched_w = sum(req_tech[s] for s in req_tech if s in candidate_tech)
        fit_pct = round((matched_w / total_w) * 100, 1) if total_w > 0 else 0
        rankings.append({"Job Role": role_name, "Fit Match %": fit_pct})
    
    df = pd.DataFrame(rankings)
    return df.sort_values(by="Fit Match %", ascending=False).reset_index(drop=True)