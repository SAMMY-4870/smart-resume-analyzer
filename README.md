https://smart-resume-analyzer-2wygtkxmtwk5lam2qnzprx.streamlit.app/
# Smart Resume Analyzer (NLP + LLaMA)

Upload resume & JD → skill matching → similarity score → AI feedback → PDF report.

## Run
conda activate C:\Users\gayak\nlp-env
pip install -r requirements.txt
streamlit run src/app_streamlit.py

## Features
- ATS score (SentenceTransformers)
- Skill extraction (rules + synonyms)
- AI feedback (TinyLlama on GPU)
- Downloadable PDF report

## Tech
Python, PyTorch, Transformers, Streamlit, scikit-learn, ReportLab

📘 PROJECT REPORT
Title: Resume Analyzer using AI & NLP
1. Introduction

The Resume Analyzer is a web-based intelligent system designed to analyze a resume and compare it with a given Job Description using Natural Language Processing (NLP) and Machine Learning techniques. The goal of this project is to help students and job seekers evaluate their resumes based on industry requirements and receive personalized improvement suggestions.

The system extracts information from resumes, identifies skills, compares them with job requirements, generates similarity scores, and provides constructive feedback along with a downloadable professional report.

2. Problem Statement

Many students struggle to understand whether their resumes match job requirements. Manually checking resumes against job descriptions is time-consuming and unreliable.

Objective:
To build a system that automatically:

Reads resumes (PDF format)

Matches them with job descriptions

Identifies missing skills

Provides AI-based feedback

Generates a downloadable professional report

3. Features

✅ Upload resume PDF
✅ Paste job description
✅ Match score calculation
✅ Skill matching & missing skills detection
✅ Personalized AI feedback
✅ Professional PDF report generation
✅ Animated and interactive UI
✅ Deployed as a public web app

4. System Architecture
User Interface (Streamlit)
        |
        v
PDF Reader → Text Extraction
        |
        v
Text Preprocessing (Cleaning)
        |
        v
Skill Extraction Module
        |
        v
Similarity Scoring Algorithm
        |
        v
AI Feedback Generator
        |
        v
PDF Report Generator

5. Technologies Used
Frontend:

Streamlit (Animated UI)

Backend:

Python 3

PyPDF

spaCy

Sentence Transformers

Scikit-learn

Transformers (LLM based feedback)

Deployment:

GitHub

Streamlit Cloud

6. Modules Explanation
1️⃣ PDF Reader

Extracts text from uploaded resume file.

2️⃣ Text Cleaner

Removes unwanted symbols, spacing, and formatting issues.

3️⃣ Skill Extractor

Identifies key skills from resume and job description.

4️⃣ Scorer

Computes similarity score using semantic embeddings.

5️⃣ AI Feedback Generator

Uses language models to create professional suggestions.

6️⃣ Report Generator

Generates resume improvement PDF report.

7. User Interface Design

The UI is designed to be:

Clean

Minimal

Responsive

Animated

User-friendly

Features include:

Progress bar animation

Welcome name with avatar

Skill tabs

PDF download button

8. Result
Sample Output:

Match Score: 53.98%

Common skills: Python, ML, Deep Learning

Missing Skills: Pandas, NumPy, PyTorch

AI Feedback: Learning roadmap, strengths, suggestions

Report: PDF download available

9. Advantages

✅ Saves time
✅ Instant evaluation
✅ Accurate skill detection
✅ ATS-style review
✅ Resume improvement guidance
✅ Easy deployment and access

10. Future Enhancements

Resume template generator

Internship recommendation system

Auto skill suggestions

Multi-language support

Career analytics dashboard

GPT-based resume rewriting

11. Conclusion

This project successfully demonstrates the use of NLP and AI to build a real-world resume assessment tool. It improves employability by guiding students toward skill development and better preparation for industry roles.

12. Developer Details

Name: Samarth Gayake
Field: Artificial Intelligence & Data Science
GitHub: https://github.com/SAMMY-4870

Project: Resume Analyzer Web App
Deployment: Streamlit Cloud
