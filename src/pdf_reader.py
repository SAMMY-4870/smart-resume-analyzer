# PDF extraction logic
# src/pdf_reader.py
from pypdf import PdfReader

def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text += "\n" + page_text
    return text.strip()
