# src/skill_extractor.py
import os
from typing import List, Set
from .text_cleaner import clean_text

# Folder where our skills files are stored
SKILL_DIR = os.path.join("data", "skills")


def _load_skills_file(filename: str) -> List[str]:
    """
    Load skills from data/skills/<filename>.
    One skill per line.
    """
    path = os.path.join(SKILL_DIR, filename)
    if not os.path.exists(path):
        # if file not found, return empty list
        return []

    skills: List[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            skill = line.strip().lower()
            if skill:
                skills.append(skill)
    return skills


def load_skills_for_domain(domain: str) -> List[str]:
    """
    Map domain name -> skills file.
    """
    mapping = {
        "AI / Data Science": "ai_ds.txt",
        "Mechanical": "mechanical.txt",
        "Civil": "civil.txt",
        "Medical": "medical.txt",
        "Pharmacy": "pharmacy.txt",
        "BSc": "bsc.txt",
        "Other": "other.txt",
    }
    filename = mapping.get(domain, "other.txt")
    return _load_skills_file(filename)


def extract_skills(text: str, domain: str) -> Set[str]:
    """
    Extract skills from text based on selected domain.
    Domain controls which skills file to use.
    """
    skills_list = load_skills_for_domain(domain)
    cleaned = clean_text(text)
    found: Set[str] = set()

    for skill in skills_list:
        if skill in cleaned:
            found.add(skill)

    return found
