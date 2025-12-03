# src/scorer.py
from typing import Dict
from sentence_transformers import SentenceTransformer, util

from .skill_extractor import extract_skills

# Load once
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def compute_similarity_score(resume_text: str, jd_text: str, domain: str) -> Dict:
    """
    Compute:
    - semantic similarity score between resume and JD
    - domain-based skills (resume / JD / common / missing)
    """
    # --- SKILLS ---
    resume_skills = sorted(extract_skills(resume_text, domain))
    jd_skills = sorted(extract_skills(jd_text, domain))

    common_skills = sorted(set(resume_skills) & set(jd_skills))
    missing_skills = sorted(set(jd_skills) - set(resume_skills))

    # --- SEMANTIC SCORE ---
    embedding_resume = model.encode(resume_text, convert_to_tensor=True)
    embedding_jd = model.encode(jd_text, convert_to_tensor=True)
    sim = util.cos_sim(embedding_resume, embedding_jd)[0][0].item()
    similarity_score = round(sim * 100, 2)

    return {
        "similarity_score": similarity_score,
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "common_skills": common_skills,
        "missing_skills": missing_skills,
    }
