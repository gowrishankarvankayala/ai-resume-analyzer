import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import ALL_SKILLS, SKILLS_DB, ACTION_VERBS


# ---------- 1. Cleaning ----------
def clean_text(text):
    """Make text lowercase and remove extra spaces/new lines."""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ---------- 2. Contact details ----------
def extract_email(text):
    """Find the first email address in the text."""
    match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    return match.group(0) if match else None


def extract_phone(text):
    """Find a phone number (10 digits, with optional country code)."""
    match = re.search(r"(\+?\d{1,3}[\s-]?)?\d{10}", text.replace(" ", ""))
    return match.group(0) if match else None


# ---------- 3. Skill extraction ----------
def extract_skills(text):
    """Find which skills from our database appear in the text."""
    text = clean_text(text)
    found = []
    for skill in ALL_SKILLS:
        # The lookarounds stop 'java' from matching inside 'javascript'
        pattern = r"(?<![a-z0-9+#])" + re.escape(skill) + r"(?![a-z0-9+#])"
        if re.search(pattern, text):
            found.append(skill)
    return found


def group_skills(skills):
    """Group found skills by category, for nicer display."""
    grouped = {}
    for category, items in SKILLS_DB.items():
        matched = [s for s in skills if s in items]
        if matched:
            grouped[category] = matched
    return grouped


# ---------- 4. Section detection ----------
SECTION_KEYWORDS = {
    "Summary / Objective": ["summary", "objective", "profile", "about me"],
    "Education": ["education", "academic", "qualification"],
    "Experience": ["experience", "internship", "work history", "employment"],
    "Projects": ["projects", "project"],
    "Skills": ["skills", "technical skills", "technologies"],
    "Certifications": ["certification", "certifications", "courses"],
}


def detect_sections(text):
    """Check which resume sections are present."""
    text = clean_text(text)
    result = {}
    for section, keywords in SECTION_KEYWORDS.items():
        result[section] = any(keyword in text for keyword in keywords)
    return result


# ---------- 5. ATS score (out of 100) ----------
def calculate_ats_score(text, skills, sections, email, phone):
    details = {}

    # Sections: 30 points
    section_score = sum(sections.values()) / len(sections) * 30
    details["Sections"] = round(section_score)

    # Skills: 25 points (15 or more skills = full marks)
    skill_score = min(len(skills), 15) / 15 * 25
    details["Skills"] = round(skill_score)

    # Contact info: 15 points
    contact_score = (8 if email else 0) + (7 if phone else 0)
    details["Contact Info"] = contact_score

    # Length: 15 points (ideal 300-900 words)
    words = len(text.split())
    if 300 <= words <= 900:
        length_score = 15
    elif 150 <= words < 300 or 900 < words <= 1200:
        length_score = 8
    else:
        length_score = 3
    details["Length"] = length_score

    # Action verbs + numbers: 15 points
    lower = clean_text(text)
    verbs_used = [v for v in ACTION_VERBS if v in lower]
    verb_score = min(len(verbs_used), 5) / 5 * 8
    has_numbers = bool(re.search(r"\d+\s?%|\d+\+", text))
    number_score = 7 if has_numbers else 0
    details["Impact Words"] = round(verb_score + number_score)

    total = min(sum(details.values()), 100)
    return total, details, verbs_used


# ---------- 6. Suggestions ----------
def generate_suggestions(text, skills, sections, email, phone, verbs_used):
    tips = []

    for section, present in sections.items():
        if not present:
            tips.append(f"Add a '{section}' section to your resume.")

    if not email:
        tips.append("Add a professional email address.")
    if not phone:
        tips.append("Add a phone number.")
    if len(skills) < 8:
        tips.append("List more relevant technical skills (aim for 10-15).")
    if len(verbs_used) < 4:
        tips.append("Start bullet points with action verbs like 'Developed', 'Built', 'Optimized'.")
    if not re.search(r"\d+\s?%|\d+\+", text):
        tips.append("Add numbers to show impact, e.g. 'Improved accuracy by 15%'.")

    words = len(text.split())
    if words < 300:
        tips.append("Your resume is too short. Add more project or experience details.")
    elif words > 900:
        tips.append("Your resume is too long. Keep it to 1-2 pages.")

    if not tips:
        tips.append("Great resume! Tailor it to each job description for best results.")
    return tips


# ---------- 7. Resume vs Job Description ----------
def match_with_job_description(resume_text, jd_text):
    """TF-IDF + cosine similarity gives a 0-100 match score."""
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([clean_text(resume_text), clean_text(jd_text)])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(score * 100, 2)


def skill_gap(resume_skills, jd_text):
    """Compare the skills the job asks for with the skills in the resume."""
    jd_skills = extract_skills(jd_text)
    matched = [s for s in jd_skills if s in resume_skills]
    missing = [s for s in jd_skills if s not in resume_skills]
    return matched, missing