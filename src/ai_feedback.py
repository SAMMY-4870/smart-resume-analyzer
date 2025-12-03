# src/ai_feedback.py
from typing import Dict, List


def _fmt(skills: List[str]) -> str:
    if not skills:
        return "none mentioned"
    return ", ".join(skills)


def generate_feedback(result: Dict) -> str:
    """
    Pure Python feedback generator – no LLM.
    Uses score + skills to create clear, motivating feedback.
    """

    score = float(result.get("similarity_score", 0.0))
    resume_skills = result.get("resume_skills", [])
    jd_skills = result.get("jd_skills", [])
    common = result.get("common_skills", [])
    missing = result.get("missing_skills", [])

    # --- Overall interpretation ---
    if score >= 80:
        level = "Excellent match – you are highly aligned with this role."
    elif score >= 60:
        level = "Good match – you are close, a few improvements will make you very strong."
    elif score >= 40:
        level = "Average match – with some focused learning and minor resume updates, you can reach a strong level."
    else:
        level = "Currently a weak match – but with clear learning steps you can significantly improve."

    # --- Strength summary bullets ---
    strengths = []
    if "python" in [s.lower() for s in common]:
        strengths.append("Good foundation in Python, which is the core language for AI & Data Science.")
    if "machine learning" in [s.lower() for s in common]:
        strengths.append("Hands-on understanding of Machine Learning concepts and workflows.")
    if "deep learning" in [s.lower() for s in common]:
        strengths.append("Exposure to Deep Learning, which is valuable for advanced AI roles.")
    if "sql" in [s.lower() for s in common]:
        strengths.append("Knowledge of SQL, useful for working with real-world data in databases.")
    if not strengths:
        strengths.append("You already have a base set of technical skills that are relevant to this role.")

    # --- Weak areas bullets (from missing) ---
    weaknesses = []
    for skill in missing:
        skill_low = skill.lower()
        if skill_low in ["numpy", "pandas"]:
            weaknesses.append("Limited visibility of core data-manipulation libraries like NumPy/Pandas.")
        elif skill_low in ["pytorch", "tensorflow"]:
            weaknesses.append("Deep learning framework experience (e.g., PyTorch/TensorFlow) is not clearly shown.")
        elif skill_low in ["nlp"]:
            weaknesses.append("NLP skills are not highlighted, which is important for text-related AI tasks.")
        else:
            weaknesses.append(f"{skill} is not clearly represented in your resume.")
    if not weaknesses:
        weaknesses.append("No major gaps; still, you can always add more project details and measurable impact.")

    # --- Resume improvement tips ---
    tips = [
        "Add 2–3 bullet points under each project explaining what you did, what tools you used, and what result you achieved (e.g., accuracy %, time saved, error reduced).",
        "Highlight your strongest skills (like Python / ML / DL / SQL) in a clear 'Skills' section at the top of your resume.",
        "Include links to your GitHub or portfolio so the recruiter can quickly see real projects.",
        "Use action verbs in your bullet points (e.g., 'built', 'implemented', 'optimized', 'deployed').",
        "Tailor the top part of your resume (summary + skills) to match the keywords from this specific Job Description."
    ]

    # --- Learning roadmap based on missing skills ---
    roadmap_lines = []
    if any(s.lower() in ["numpy", "pandas"] for s in missing):
        roadmap_lines.append("Week 1–2: Practice NumPy & Pandas through small data analysis projects (Kaggle datasets, CSVs, etc.).")
    if any(s.lower() == "nlp" for s in missing):
        roadmap_lines.append("Week 3–4: Learn basic NLP – text cleaning, tokenization, sentiment analysis using libraries like NLTK or spaCy.")
    if any(s.lower() in ["pytorch", "tensorflow"] for s in missing):
        roadmap_lines.append("Month 2: Build 1–2 deep learning projects using PyTorch or TensorFlow (image classification, text classification, etc.).")

    if not roadmap_lines:
        roadmap_lines.append("Week 1–2: Polish current ML/DL projects, add metrics and deploy at least one model (Streamlit, Flask or similar).")
        roadmap_lines.append("Week 3–4: Learn basic MLOps concepts – version control (Git), virtual environments, and experiment tracking.")
        roadmap_lines.append("Month 2–3: Contribute to an open-source AI or data science project to gain real-world experience.")

    # --- Personal statement (simple generated paragraph) ---
    strong_skill_text = _fmt(common) if common else _fmt(resume_skills)
    personal_statement = (
        "I am an AI and Data Science learner with a strong interest in building practical, real-world solutions. "
        f"My current strengths include {strong_skill_text}. "
        "I enjoy solving problems step by step, experimenting with models, and learning from mistakes. "
        "Over the next few months, I plan to deepen my understanding of core data tools and ML frameworks, "
        "while working on projects that clearly show impact. I am motivated to grow into a confident AI engineer "
        "who can convert data and ideas into useful applications."
    )

    # --- Build final feedback text ---
    lines = []
    lines.append(f"Overall Evaluation: {level}")
    lines.append("")
    lines.append("Strength Summary:")
    for s in strengths:
        lines.append(f"- {s}")

    lines.append("")
    lines.append("Weak Areas / Gaps:")
    for w in weaknesses:
        lines.append(f"- {w}")

    lines.append("")
    lines.append("Resume Improvement Tips:")
    for i, tip in enumerate(tips, start=1):
        lines.append(f"{i}. {tip}")

    lines.append("")
    lines.append("Learning Roadmap:")
    for step in roadmap_lines:
        lines.append(f"- {step}")

    lines.append("")
    lines.append("Professional Personal Statement:")
    lines.append(personal_statement)

    return "\n".join(lines)
