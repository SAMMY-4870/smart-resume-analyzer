from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil, uuid, os

from src.pdf_reader import extract_text_from_pdf
from src.scorer import compute_similarity_score
from src.ai_feedback import generate_feedback
from src.report import make_pdf

app = FastAPI(title="Smart Resume Analyzer API")

# Allow frontend (GitHub website) to talk with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Later we will restrict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create static folder for reports if not exists
os.makedirs("static", exist_ok=True)

# Serve PDF reports
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    jd: str = Form(...)
):
    # ---- Save uploaded resume ----
    file_id = str(uuid.uuid4())
    temp_path = f"temp_{file_id}.pdf"

    with open(temp_path, "wb") as f:
        shutil.copyfileobj(resume.file, f)

    # ---- Extract resume text ----
    resume_text = extract_text_from_pdf(temp_path)

    # ---- Analyze ----
    result = compute_similarity_score(resume_text, jd)

    # ---- AI Feedback ----
    ai_text = generate_feedback(result)

    # ---- Generate PDF report ----
    pdf_path = f"static/report_{file_id}.pdf"
    make_pdf(result, ai_text, out=pdf_path)

    # ---- Cleanup temp file ----
    os.remove(temp_path)

    # ---- JSON Response ----
    return {
        "score": result["similarity_score"],
        "resume_skills": result["resume_skills"],
        "jd_skills": result["jd_skills"],
        "common": result["common_skills"],
        "missing": result["missing_skills"],
        "ai_feedback": ai_text,
        "report_url": f"/static/report_{file_id}.pdf"
    }
