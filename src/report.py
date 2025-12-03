from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def make_pdf(result, ai_text, out="report.pdf"):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(out)
    story = []
    def add(t): story.extend([Paragraph(t,styles["BodyText"]), Spacer(1,8)])

    add(f"<b>Match Score:</b> {result['similarity_score']}%")
    add(f"<b>Common Skills:</b> {', '.join(result['common_skills'])}")
    add(f"<b>Missing Skills:</b> {', '.join(result['missing_skills'])}")
    add("<b>AI Feedback</b><br/>" + ai_text.replace("\n","<br/>"))
    doc.build(story)
    return out
