# src/resume_generator.py
import os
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


def generate_resume_pdf(data: Dict, out_path: str = "auto_resume.pdf") -> str:
    """
    Generate compact one-page resume PDF using Times New Roman:
    - Name: 16
    - Section Headings / Important titles: 12
    - Body text: 10
    """
    register_times_new_roman()

    # Try use custom TNR, else fallback
    font_name = (
        "Times-Roman-Custom"
        if "Times-Roman-Custom" in pdfmetrics.getRegisteredFontNames()
        else "Times-Roman"
    )

    c = canvas.Canvas(out_path, pagesize=A4)
    width, height = A4

    left_margin = 40
    right_margin = 40
    top_margin = height - 40
    y = top_margin

    # ---------- NAME (16) ----------
    name = data.get("name", "YOUR NAME")
    c.setFont(font_name, 16)  # Name size 16
    c.drawCentredString(width / 2, y, name)
    y -= 20

    # ---------- CONTACT LINE (10) ----------
    phone = data.get("phone", "")
    email = data.get("email", "")
    location = data.get("location", "")
    github = data.get("github", "")

    contact_parts = [p for p in [phone, email, location, github] if p]
    contact_line = " | ".join(contact_parts)

    c.setFont(font_name, 10)
    c.drawCentredString(width / 2, y, contact_line)
    y -= 20

    # Divider line
    c.line(left_margin, y, width - right_margin, y)
    y -= 14

    # Helper: section heading (12)
    def section(title: str, cur_y: float) -> float:
        c.setFont(font_name, 12)  # heading 12
        c.drawString(left_margin, cur_y, title.upper())
        return cur_y - 14

    max_width = width - left_margin - right_margin

    # ---------- PROFILE ----------
    profile = data.get("profile", "")
    if profile:
        y = section("Profile", y)
        y = _draw_wrapped_text(
            c, profile, left_margin, y, max_width, font_name, 10, leading=12
        )
        y -= 6

    # ---------- EDUCATION ----------
    edu_list: List[Dict] = data.get("education", [])
    if edu_list:
        y = section("Education", y)
        for edu in edu_list:
            degree = edu.get("degree", "")
            college = edu.get("college", "")
            year = edu.get("year", "")
            detail = edu.get("detail", "")

            # Degree / title line – 12
            c.setFont(font_name, 12)  # important line 12
            c.drawString(left_margin, y, degree)
            if year:
                c.setFont(font_name, 10)
                c.drawRightString(width - right_margin, y, year)
            y -= 12

            # College + details (10)
            txt = college
            if txt:
                y = _draw_wrapped_text(
                    c, txt, left_margin + 10, y, max_width, font_name, 10, leading=12
                )
            if detail:
                y = _draw_wrapped_text(
                    c,
                    detail,
                    left_margin + 10,
                    y,
                    max_width,
                    font_name,
                    10,
                    leading=12,
                )
            y -= 4

        y -= 4

    # ---------- SKILLS ----------
    skills = data.get("skills", {})
    if skills:
        y = section("Skills", y)
        for cat, items in skills.items():
            line = f"{cat}: " + ", ".join(items)
            y = _draw_wrapped_text(
                c, line, left_margin + 10, y, max_width, font_name, 10, leading=12
            )
            y -= 2
        y -= 6

    # ---------- PROJECTS ----------
    projects: List[Dict] = data.get("projects", [])
    if projects:
        y = section("Projects", y)
        for proj in projects:
            title = proj.get("title", "")
            desc = proj.get("desc", "")
            tech = proj.get("tech", "")

            # Project title 12
            if title:
                c.setFont(font_name, 12)
                c.drawString(left_margin, y, title)
                y -= 12

            # Description 10
            if desc:
                y = _draw_wrapped_text(
                    c,
                    desc,
                    left_margin + 10,
                    y,
                    max_width,
                    font_name,
                    10,
                    leading=12,
                )

            # Tech stack
            if tech:
                line = "Tech stack: " + tech
                y = _draw_wrapped_text(
                    c,
                    line,
                    left_margin + 10,
                    y,
                    max_width,
                    font_name,
                    10,
                    leading=12,
                )

            y -= 6

            if y < 80:  # new page if needed (rare for one-page)
                c.showPage()
                y = top_margin

    # ---------- INTERNSHIP ----------
    internships: List[Dict] = data.get("internships", [])
    if internships:
        y = section("Internship / Experience", y)
        for intern in internships:
            role = intern.get("role", "")
            company = intern.get("company", "")
            duration = intern.get("duration", "")
            resp = intern.get("resp", "")

            line = f"{role} – {company}"
            c.setFont(font_name, 12)
            c.drawString(left_margin, y, line)
            if duration:
                c.setFont(font_name, 10)
                c.drawRightString(width - right_margin, y, duration)
            y -= 12

            if resp:
                y = _draw_wrapped_text(
                    c,
                    resp,
                    left_margin + 10,
                    y,
                    max_width,
                    font_name,
                    10,
                    leading=12,
                )
            y -= 4

    # ---------- CERTIFICATIONS ----------
    certs: List[str] = data.get("certifications", [])
    if certs:
        y = section("Certifications", y)
        for cert in certs:
            y = _draw_wrapped_text(
                c,
                "• " + cert,
                left_margin + 10,
                y,
                max_width,
                font_name,
                10,
                leading=12,
            )
        y -= 4

    # ---------- HACKATHONS / ACTIVITIES ----------
    hacks: List[str] = data.get("hackathons", [])
    if hacks:
        y = section("Hackathons / Activities", y)
        for h in hacks:
            y = _draw_wrapped_text(
                c,
                "• " + h,
                left_margin + 10,
                y,
                max_width,
                font_name,
                10,
                leading=12,
            )

    c.showPage()
    c.save()
    return out_path
