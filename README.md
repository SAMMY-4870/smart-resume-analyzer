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
