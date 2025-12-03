from src.pdf_reader import extract_text_from_pdf
from src.scorer import compute_similarity_score
from src.ai_feedback import generate_feedback
from src.report import make_pdf


def analyze_resume(resume_pdf_path: str, jd_text_path: str):
    print("📄 Reading resume...")
    resume_text = extract_text_from_pdf(resume_pdf_path)

    print("📄 Reading job description...")
    with open(jd_text_path, "r", encoding="utf-8") as f:
        jd_text = f.read()

    print("🧠 Analyzing resume vs job description...")
    result = compute_similarity_score(resume_text, jd_text)

    # ---------- BASIC RESULT ----------
    print("\n==============================")
    print("✅ Resume Analyzer Result")
    print("==============================")
    print(f"📊 Match Score: {result['similarity_score']} %")

    print("\n🧰 Resume Skills:")
    print(", ".join(result["resume_skills"]) if result["resume_skills"] else "None")

    print("\n📝 JD Required Skills:")
    print(", ".join(result["jd_skills"]) if result["jd_skills"] else "None")

    print("\n✅ Common Skills:")
    print(", ".join(result["common_skills"]) if result["common_skills"] else "None")

    print("\n❌ Missing Skills:")
    print(", ".join(result["missing_skills"]) if result["missing_skills"] else "None")

    # ---------- AI FEEDBACK ----------
    print("\n🤖 Generating AI feedback using LLaMA/TinyLlama...")
    ai_text = generate_feedback(result)

    print("\n==============================")
    print("🤖 AI FEEDBACK")
    print("==============================")
    print(ai_text)

    # ---------- PDF REPORT ----------
    print("\n📄 Generating PDF report...")
    pdf_path = make_pdf(result, ai_text)

    print(f"✅ Report saved as: {pdf_path}")


if __name__ == "__main__":
    analyze_resume(
        resume_pdf_path="data/resumes/resume1.pdf",   # Your resume file
        jd_text_path="data/jds/sample_jd.txt",        # JD file
    )
