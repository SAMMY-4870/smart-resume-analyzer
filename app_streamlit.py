import os
import time
import streamlit as st

from src.pdf_reader import extract_text_from_pdf
from src.scorer import compute_similarity_score
from src.ai_feedback import generate_feedback
from src.report import make_pdf
from src.resume_generator import generate_resume_pdf  # PDF builder

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="🧠",
    layout="wide",
)

# ---------- TEXT HINTS / TEMPLATES ----------
RESUME_TEMPLATES = {
    "AI / Data Science": "AI/DS focused sections: Profile, Education, Skills (Python, ML, DL, SQL, NumPy, Pandas...), Projects, Internships, Certifications.",
    "Mechanical": "Mechanical engineering sections: Profile, Education, Design/Analysis Skills (AutoCAD, SolidWorks, ANSYS...), Projects, Internships, Workshops.",
    "Civil": "Civil engineering sections: Profile, Education, RCC, Surveying, AutoCAD/STAAD, Projects, Site Experience.",
    "Medical": "Medical/Nursing sections: Education, Clinical postings, Skills, Trainings, Certifications.",
    "Pharmacy": "Pharmacy sections: Education, Pharmacology, Dispensing, Clinical Pharmacy/Industrial training, Certifications.",
    "BSc": "BSc sections: Education, Lab skills, Projects/Practicals, Certifications.",
    "Other": "General student/fresher layout: Profile, Education, Skills, Projects, Internships, Certifications.",
}

SKILL_HINTS = {
    "AI / Data Science": """
**Suggested skills for AI / DS:**
- Programming: Python, SQL, Java
- ML/DL: Machine Learning, Deep Learning, NLP
- Libraries: NumPy, Pandas, Scikit-learn, PyTorch, TensorFlow
- Visualization: Power BI, Tableau, Matplotlib, Seaborn
- Others: Git/GitHub, Data Structures, Statistics
""",
    "Mechanical": """
**Suggested skills for Mechanical:**
- Design: AutoCAD, SolidWorks, CATIA
- Analysis: ANSYS, FEA, CFD
- Core: Thermodynamics, SOM, Fluid Mechanics, Manufacturing
""",
    "Civil": """
**Suggested skills for Civil:**
- Design/Analysis: AutoCAD, STAAD Pro, ETABS, Revit
- Core: RCC Design, Surveying, Geotechnical, Estimation & Costing
""",
    "Medical": """
**Suggested skills for Medical/Nursing:**
- Patient care, Case history taking, Clinical procedures
- Anatomy, Physiology, Pathology, Pharmacology
""",
    "Pharmacy": """
**Suggested skills for Pharmacy:**
- Pharmacology, Pharmaceutics, Dispensing, Clinical Pharmacy
- GMP, GCP, Prescription handling, Drug safety / PV
""",
    "BSc": """
**Suggested skills for BSc (Science):**
- Lab techniques, Titration, Spectroscopy, Chromatography
- Data analysis, Excel/SPSS/MATLAB, Report writing
""",
    "Other": """
**Suggested skills (general):**
- MS Office, Excel, PowerPoint
- Communication, Teamwork, Problem solving, Time management
""",
}

# ---------- CUSTOM STYLING ----------
CUSTOM_CSS = """
<style>

/* Page background */
.main {
    background: linear-gradient(135deg, #eef2ff, #fdf2ff);
}

/* Center content box */
.block-container {
    max-width: 1200px;
    margin: auto;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0f172a;
}
[data-testid="stSidebar"] * {
    color: white !important;
}

/* Animated Title */
.app-title {
    font-size: 2.6rem;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(270deg, #22c55e, #3b82f6, #ec4899, #f97316);
    background-size: 800% 800%;
    -webkit-background-clip: text;
    color: transparent;
    animation: titleGradient 2.5s linear infinite;
}

/* Animation */
@keyframes titleGradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Subtitle */
.app-subtitle {
    text-align: center;
    color: #475569;
    margin-bottom: 1.3rem;
    font-weight: 500;
}

/* Card layout */
.card {
    background: white;
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 10px 25px rgba(15,23,42,0.08);
    border: 1px solid #e5e7eb;
}

/* Labels */
.label-text {
    font-weight: 800;
    font-size: 1.05rem;
    margin-bottom: 0.3rem;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #ec4899, #f97316);
    border: none;
    color: white;
    font-weight: 700;
    border-radius: 999px;
    box-shadow: 0 8px 15px rgba(236,72,153,.4);
}

/* File upload */
.stFileUploader {
    background: #f8fafc;
    border-radius: 10px;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    border-radius: 999px;
    padding: 6px 14px;
}

/* Profile / avatar */
.profile-container {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 12px;
}

.avatar-circle {
    width: 56px;
    height: 56px;
    border-radius: 999px;
    background: linear-gradient(135deg,#6366f1,#ec4899);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-weight: 800;
    font-size: 1.2rem;
    box-shadow: 0 8px 16px rgba(79,70,229,0.4);
}

.profile-text-main {
    font-size: 1.8rem;
    font-weight: 900;
    color: #0f172a;
}

.profile-text-sub {
    font-size: 0.9rem;
    color: #6b7280;
}

</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## Resume Analyzer")
    st.markdown("### Created by Samarth Gayake")
    st.caption("Artificial Intelligence & Data Science Student")
    st.markdown("[🌐 GitHub Profile](https://github.com/SAMMY-4870)")
    st.markdown("---")
    st.markdown(
        """
    ### How to use Analyzer:
    1. Enter your name  
    2. Select your domain/field  
    3. Paste Job Description  
    4. Upload resume PDF  
    5. Click **Analyze**  
    
    ✅ Skill match  
    ✅ Missing skills  
    ✅ Smart feedback  
    ✅ Download PDF
    """
    )
    st.markdown("---")
    st.markdown("### Resume Template Idea")
    temp_domain = st.selectbox(
        "Select field",
        ["AI / Data Science", "Mechanical", "Civil", "Medical", "Pharmacy", "BSc", "Other"],
        key="tmpl_domain",
    )
    st.write(RESUME_TEMPLATES[temp_domain])

# ---------- HEADER ----------
st.markdown("<div class='app-title'>Resume Analyzer</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='app-subtitle'>Analyze your resume or generate a new ATS-friendly PDF resume.</div>",
    unsafe_allow_html=True,
)

# ========= MAIN TABS =========
tab_analyzer, tab_builder = st.tabs(["🔍 Resume Analyzer", "🧾 Resume Builder (PDF)"])

# =====================================================
#                    ANALYZER TAB
# =====================================================
with tab_analyzer:
    input_col, output_col = st.columns([1.1, 1.5])

    with input_col:
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.markdown("<div class='label-text'>Your Name</div>", unsafe_allow_html=True)
        user_name = st.text_input(
            "",
            placeholder="Enter your name (e.g., Samarth Gayake)",
            label_visibility="collapsed",
        )

        st.markdown(
            "<div class='label-text'>Your Field / Domain</div>", unsafe_allow_html=True
        )
        domain = st.selectbox(
            "",
            [
                "AI / Data Science",
                "Mechanical",
                "Civil",
                "Medical",
                "Pharmacy",
                "BSc",
                "Other",
            ],
            label_visibility="collapsed",
            key="domain_analyzer",
        )

        st.markdown(
            "<div class='label-text'>Job Description</div>", unsafe_allow_html=True
        )
        jd_text = st.text_area(
            "",
            height=430,
            placeholder="Paste Job Description here...",
            label_visibility="collapsed",
        )

        st.markdown(
            "<div class='label-text'>Upload Resume (PDF)</div>", unsafe_allow_html=True
        )
        uploaded_pdf = st.file_uploader(
            "",
            type=["pdf"],
            label_visibility="collapsed",
        )

        analyze_clicked = st.button("🚀 Analyze Resume", use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)

    with output_col:
        result_holder = st.empty()

    def get_initials(name: str) -> str:
        if not name.strip():
            return "U"
        parts = name.strip().split()
        if len(parts) == 1:
            return parts[0][0].upper()
        return (parts[0][0] + parts[-1][0]).upper()

    if analyze_clicked:
        with output_col:
            if not uploaded_pdf:
                st.warning("Please upload your resume PDF.")
            elif not jd_text.strip():
                st.warning("Please paste Job Description.")
            else:
                progress = st.progress(0)
                status_text = st.empty()

                status_text.text("Saving resume file...")
                temp_path = "temp_resume.pdf"
                with open(temp_path, "wb") as f:
                    f.write(uploaded_pdf.read())
                progress.progress(20)

                status_text.text("Extracting text from PDF...")
                resume_text = extract_text_from_pdf(temp_path)
                progress.progress(40)

                status_text.text("Comparing resume with job description...")
                result = compute_similarity_score(resume_text, jd_text, domain)
                progress.progress(60)

                status_text.text("Generating feedback...")
                feedback = generate_feedback(result)
                progress.progress(85)

                status_text.text("Building PDF report...")
                pdf_path = make_pdf(result, feedback, out="resume_report.pdf")
                progress.progress(100)

                time.sleep(0.3)
                progress.empty()
                status_text.empty()
                os.remove(temp_path)

                st.balloons()

                score = float(result["similarity_score"])
                initials = get_initials(user_name)
                hello_name = user_name.strip() if user_name.strip() else "Candidate"

                with result_holder.container():
                    st.markdown("<div class='card'>", unsafe_allow_html=True)

                    st.markdown(
                        f"""
                        <div class="profile-container">
                            <div class="avatar-circle">{initials}</div>
                            <div>
                                <div class="profile-text-main">Hello, {hello_name}! 👋</div>
                                <div class="profile-text-sub">
                                    Domain selected: <b>{domain}</b> &nbsp;|&nbsp; Here is your personalized resume analysis.
                                </div>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    c1, c2, c3 = st.columns(3)

                    with c1:
                        st.metric("Match Score (%)", f"{score:.2f}")

                    with c2:
                        if score >= 80:
                            level = "Excellent fit 🎯"
                        elif score >= 60:
                            level = "Good fit 👍"
                        elif score >= 40:
                            level = "Average fit 📝"
                        else:
                            level = "Needs improvement ⚠️"
                        st.write("**Overall Fit**")
                        st.write(level)

                    with c3:
                        st.write("**Files**")
                        st.write(f"📄 {uploaded_pdf.name}")
                        st.write("📋 JD pasted")

                    st.divider()

                    tab1, tab2, tab3 = st.tabs(["Summary", "Skills", "AI Feedback & PDF"])

                    with tab1:
                        st.write("### 📊 Summary")
                        c4, c5 = st.columns(2)
                        with c4:
                            st.write("**✅ Common Skills**")
                            st.write(
                                ", ".join(result["common_skills"])
                                if result["common_skills"]
                                else "None detected."
                            )
                        with c5:
                            st.write("**❌ Missing Skills**")
                            st.write(
                                ", ".join(result["missing_skills"])
                                if result["missing_skills"]
                                else "No major gaps."
                            )

                    with tab2:
                        st.write("### 🧰 Skill Breakdown")
                        c6, c7 = st.columns(2)
                        with c6:
                            st.write("**From Your Resume**")
                            st.write(
                                ", ".join(result["resume_skills"])
                                if result["resume_skills"]
                                else "No skills detected – add a clear Skills section."
                            )
                        with c7:
                            st.write("**From Job Description**")
                            st.write(
                                ", ".join(result["jd_skills"])
                                if result["jd_skills"]
                                else "No skills extracted from JD."
                            )

                    with tab3:
                        st.write("### 🤖 Feedback & 📄 Report")
                        st.text(feedback)

                        with open(pdf_path, "rb") as f:
                            st.download_button(
                                "⬇ Download PDF Report",
                                data=f.read(),
                                file_name="resume_report.pdf",
                                mime="application/pdf",
                                use_container_width=True,
                            )

                    st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
#                 RESUME BUILDER TAB
# =====================================================
with tab_builder:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Auto-fill Resume Builder (PDF)")

    # ---- Basic info ----
    col1, col2 = st.columns(2)
    with col1:
        b_name = st.text_input("Full Name *", value="")
        b_phone = st.text_input("Phone", value="")
        b_email = st.text_input("Email", value="")
        b_location = st.text_input("Location", value="")
    with col2:
        b_github = st.text_input("GitHub (optional)", value="github.com/yourprofile")
        builder_domain = st.selectbox(
            "Your Field / Domain",
            ["AI / Data Science", "Mechanical", "Civil", "Medical", "Pharmacy", "BSc", "Other"],
            key="builder_domain",
        )

    # Skill hints according to domain
    st.markdown(SKILL_HINTS.get(builder_domain, SKILL_HINTS["Other"]))

    b_profile = st.text_area(
        "Short Profile / Objective (2–3 lines)",
        height=90,
        help="Example: Energetic AI & Data Science student with strong foundations in Python, ML, and problem solving.",
    )

    # ---- Education ----
    st.markdown("### Education")
    e_col1, e_col2 = st.columns(2)
    with e_col1:
        edu_degree = st.text_input("Latest Degree (e.g., B.Tech in AI & DS)")
        edu_college = st.text_input("College / University")
    with e_col2:
        edu_year = st.text_input("Year / Duration (e.g., 2023–2027)")
        edu_detail = st.text_input("CGPA / Percentage / Detail")

    # ---- Skills ----
    st.markdown("### Skills")
    s_col1, s_col2 = st.columns(2)
    with s_col1:
        prog_skills = st.text_input("Programming (comma separated)", value="Python, SQL")
        tools_skills = st.text_input("Tools / Libraries", value="NumPy, Pandas, Scikit-learn")
    with s_col2:
        other_skills = st.text_input("Other Skills", value="Problem solving, Communication")

    # ---- Projects (multiple) ----
    st.markdown("### Projects")
    proj_count = st.number_input("How many projects do you want to add?", 1, 5, 1, step=1)
    projects = []
    for i in range(int(proj_count)):
        with st.expander(f"Project {i+1}", expanded=(i == 0)):
            p_title = st.text_input(f"Title {i+1}", key=f"proj_title_{i}")
            p_desc = st.text_area(f"Description {i+1}", height=70, key=f"proj_desc_{i}")
            p_tech = st.text_input(f"Tech stack {i+1}", key=f"proj_tech_{i}", value="")

            if p_title or p_desc or p_tech:
                projects.append(
                    {
                        "title": p_title,
                        "desc": p_desc,
                        "tech": p_tech,
                    }
                )

    # ---- Internship / Experience (multiple) ----
    st.markdown("### Internship / Experience")
    intern_count = st.number_input("How many internships/experiences?", 0, 5, 1, step=1)
    internships = []
    for i in range(int(intern_count)):
        with st.expander(f"Internship {i+1}", expanded=(i == 0)):
            i_role = st.text_input(f"Role {i+1}", key=f"in_role_{i}")
            i_company = st.text_input(f"Company {i+1}", key=f"in_company_{i}")
            i_duration = st.text_input(f"Duration {i+1}", key=f"in_dur_{i}", value="")
            i_resp = st.text_area(f"Main work / responsibilities {i+1}", height=70, key=f"in_resp_{i}")

            if i_role or i_company or i_resp:
                internships.append(
                    {
                        "role": i_role,
                        "company": i_company,
                        "duration": i_duration,
                        "resp": i_resp,
                    }
                )

    # ---- Certifications / Hackathons ----
    st.markdown("### Certifications / Hackathons (optional)")
    cert_text = st.text_area(
        "Certifications (one per line)",
        height=80,
        value="Data Science Bootcamp - Coursera\nMachine Learning A-Z - Udemy",
    )
    hack_text = st.text_area(
        "Hackathons / Activities (one per line)",
        height=80,
        value="AI Hackathon 2023 - 2nd Place\nCollege Coding Contest - Winner",
    )

    if st.button("🧾 Generate PDF Resume", use_container_width=True):
        if not b_name.strip():
            st.error("Please enter your name.")
        else:
            edu_list = []
            if edu_degree or edu_college:
                edu_list.append(
                    {
                        "degree": edu_degree,
                        "college": edu_college,
                        "year": edu_year,
                        "detail": edu_detail,
                    }
                )

            skills_dict = {
                "Programming": [s.strip() for s in prog_skills.split(",") if s.strip()],
                "Tools / Libraries": [s.strip() for s in tools_skills.split(",") if s.strip()],
                "Other": [s.strip() for s in other_skills.split(",") if s.strip()],
            }

            certs = [l.strip() for l in cert_text.splitlines() if l.strip()]
            hacks = [l.strip() for l in hack_text.splitlines() if l.strip()]

            resume_data = {
                "name": b_name,
                "phone": b_phone,
                "email": b_email,
                "location": b_location,
                "github": b_github,
                "profile": b_profile,
                "education": edu_list,
                "skills": skills_dict,
                "projects": projects,
                "internships": internships,
                "certifications": certs,
                "hackathons": hacks,
            }

            pdf_out = generate_resume_pdf(resume_data, out_path="auto_resume.pdf")
            with open(pdf_out, "rb") as f:
                st.success("Resume PDF generated successfully!")
                st.download_button(
                    "⬇ Download Generated Resume",
                    data=f.read(),
                    file_name="Resume_Auto.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )

    st.markdown("</div>", unsafe_allow_html=True)
# End of app_streamlit.py
from typing import Dict, List
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont
def make_pdf(result: Dict, ai_feedback: str, out: str = "resume_analysis_report.pdf") -> str:
    """
    Generate PDF report for resume analysis.
    """
    register_times_new_roman()

    c = canvas.Canvas(out, pagesize=A4)
    width, height = A4
    margin = inch * 0.75
    usable_width = width - 2 * margin
    y_position = height - margin

    # Title
    c.setFont("Times-Roman-Custom", 20)
    c.drawCentredString(width / 2, y_position, "Resume Analysis Report")
    y_position -= 30

    # Match Score
    c.setFont("Times-Roman-Custom", 14)
    c.drawString(margin, y_position, f"Match Score: {result['similarity_score']} %")
    y_position -= 25

    # Skills Sections
    sections = [
        ("Resume Skills", result["resume_skills"]),
        ("JD Required Skills", result["jd_skills"]),
        ("Common Skills", result["common_skills"]),
        ("Missing Skills", result["missing_skills"]),
    ]

    for title, skills in sections:
        c.setFont("Times-Roman-Custom", 12)
        c.drawString(margin, y_position, f"{title}:")
        y_position -= 15
        skills_text = ", ".join(skills) if skills else "None"
        y_position = _draw_wrapped_text(
            c,
            skills_text,
            margin + 15,
            y_position,
            usable_width - 15,
            "Times-Roman-Custom",
            11,
            leading=14,
        )
        y_position -= 10

    # AI Feedback
    c.setFont("Times-Roman-Custom", 12)
    c.drawString(margin, y_position, "AI Feedback:")
    y_position -= 15
    y_position = _draw_wrapped_text(
        c,
        ai_feedback,
        margin + 15,
        y_position,
        usable_width - 15,
        "Times-Roman-Custom",
        11,
        leading=14,
    )

    c.save()
    return out
def register_times_new_roman():
    """Register Times New Roman font if available. """
    try:
        pdfmetrics.registerFont(
            TTFont("Times-Roman-Custom", r"C:\Windows\Fonts\times.ttf")
        )
    except Exception:
        pass
def _draw_wrapped_text(
    c: canvas.Canvas,
    text: str,
    x: float,
    y: float,
    max_width: float,
    font_name: str,
    font_size: int,
    leading: int = 12,
) -> float:
    """
    Draw multi-line wrapped text at x,y.
    Returns new y position after drawing.
    """
    from textwrap import wrap

    if not text:
        return y

    c.setFont(font_name, font_size)
    max_chars = int(max_width / (font_size * 0.5))
    lines: List[str] = []
    for para in text.split("\n"):
        if para.strip():
            lines.extend(wrap(para, max_chars))
        else:
            lines.append("")

    for line in lines:
        c.drawString(x, y, line)
        y -= leading

    return y
# End of report.py
# src/report.py
from typing import Dict, List
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics    
def register_times_new_roman():
    """
    Register Times New Roman font.
    On Windows this usually works. If it fails, fallback to built-in Times-Roman.
    """
    try:
        # You can adjust path if needed
        pdfmetrics.registerFont(
            TTFont("Times-Roman-Custom", r"C:\Windows\Fonts\times.ttf")
        )
    except Exception:
        # Ignore if not found – we will just use default Times-Roman
        pass    
def _draw_wrapped_text(
    c: canvas.Canvas,
    text: str,
    x: float,
    y: float,
    max_width: float,
    font_name: str,
    font_size: int,
    leading: int = 12,
):
    """
    Draw multi-line wrapped text at x,y.
    Returns new y position after drawing.
    """
    from textwrap import wrap

    if not text:
        return y

    c.setFont(font_name, font_size)
    # rough estimate of chars per line
    max_chars = int(max_width / (font_size * 0.5))
    lines: List[str] = []
    for para in text.split("\n"):
        if para.strip():
            lines.extend(wrap(para, max_chars))
        else:
            lines.append("")

    for line in lines:
        c.drawString(x, y, line)
        y -= leading

    return y