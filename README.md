# 📄 AI Resume Analyzer

A web app that analyzes a resume and gives an ATS score, skill analysis, job-description match and improvement suggestions.

## Features
- Upload resume in PDF or DOCX format
- ATS score out of 100 with a breakdown
- Skill extraction grouped by category
- Resume section detection (Education, Projects, Skills, etc.)
- Job description matching using TF-IDF and cosine similarity
- Missing skills (skill gap) analysis
- Personalized improvement suggestions

## Tech Stack
Python, Streamlit, scikit-learn, pdfplumber, python-docx, Regex

## How It Works
1. **Parsing:** extracts text from the uploaded PDF/DOCX
2. **Extraction:** finds email, phone and skills using regex and a skills database
3. **Scoring:** weighted ATS score (sections 30, skills 25, contact 15, length 15, impact words 15)
4. **Matching:** TF-IDF vectors and cosine similarity compare the resume with a job description
5. **Suggestions:** rule-based tips for weak areas

## Project Structure
```
├── app.py              # Streamlit web interface
├── resume_parser.py    # Reads text from PDF/DOCX
├── analyzer.py         # Skills, sections, scoring, matching
├── skills.py           # Skills database
└── requirements.txt    # Libraries needed
```

## Run Locally
```bash
git clone https://github.com/gowrishankarvankayala/ai-resume-analyzer.git
cd ai-resume-analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
```

## Limitations
- Works only with text-based PDFs (not scanned images)
- Skill detection depends on the skills database in `skills.py`
- Scoring is rule-based and approximate, not a real ATS

## Future Improvements
- LLM-based feedback on resume bullet points
- OCR for scanned resumes
- Downloadable PDF report

## What I Learned
- Extracting text from PDF/DOCX files with pdfplumber and python-docx
- Using regular expressions for emails, phones and skill matching
- How TF-IDF and cosine similarity measure text similarity
- Building and testing a project in small modules
- Building a web interface with Streamlit

## Privacy
Uploaded resumes are processed in memory and are not stored by this app.

## Author
Gowri Shankar Vankayala
[LinkedIn](www.linkedin.com/in/gowri-shankar-vankayala-1891442a6) | [GitHub](https://github.com/gowrishankarvankayala)
