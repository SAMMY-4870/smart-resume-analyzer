# Text preprocessing logic
# src/text_cleaner.py
import re

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)           # multiple spaces -> single
    text = re.sub(r'[^\w\s\+\#]', ' ', text)   # remove weird punctuation but keep C++, C#, etc.
    return text.strip()
