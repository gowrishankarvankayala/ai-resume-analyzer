import streamlit as st
from resume_parser import extract_text
from analyzer import (
    extract_email, extract_phone, extract_skills, group_skills,
    detect_sections, calculate_ats_score, generate_suggestions,
    match_with_job_description, skill_gap,
)

# ---------- Page setup ----------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="centered")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get an ATS score, skill analysis and improvement tips.")

# ---------- Inputs ----------
uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
job_description = st.text_area("Paste Job Description (optional)", height=150)

# ---------- Run analysis when the button is clicked ----------
if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.warning("Please upload a resume first.")
        st.stop()

    # 1. Read the resume text
    text = extract_text(uploaded_file)
    if not text.strip():
        st.error("Could not read text. If your PDF is a scanned image, use a text-based PDF.")
        st.stop()

    # 2. Run the analysis
    email = extract_email(text)
    phone = extract_phone(text)
    skills = extract_skills(text)
    sections = detect_sections(text)
    score, details, verbs_used = calculate_ats_score(text, skills, sections, email, phone)
    tips = generate_suggestions(text, skills, sections, email, phone, verbs_used)

    # 3. Show the ATS score
    st.header("📊 ATS Score")
    st.metric("Overall Score", f"{score} / 100")
    st.progress(score / 100)

    cols = st.columns(len(details))
    for col, (name, value) in zip(cols, details.items()):
        col.metric(name, value)

    # 4. Contact info
    st.header("📞 Contact Info")
    st.write(f"**Email:** {email or 'Not found'}")
    st.write(f"**Phone:** {phone or 'Not found'}")

    # 5. Skills
    st.header("🛠️ Skills Found")
    if skills:
        for category, items in group_skills(skills).items():
            st.write(f"**{category}:** " + ", ".join(items))
    else:
        st.write("No known skills detected.")

    # 6. Sections
    st.header("📑 Sections")
    for section, present in sections.items():
        st.write(("✅ " if present else "❌ ") + section)

    # 7. Job description matching (only if the user pasted one)
    if job_description.strip():
        st.header("🎯 Job Description Match")
        match_score = match_with_job_description(text, job_description)
        st.metric("Match Score", f"{match_score} %")
        st.caption("A full resume vs a short job description usually gives 10-40%. Focus on the skill gap below.")
        matched, missing = skill_gap(skills, job_description)
        st.write("**Matched skills:** " + (", ".join(matched) or "None"))
        st.write("**Missing skills:** " + (", ".join(missing) or "None 🎉"))

    # 8. Suggestions
    st.header("💡 Suggestions")
    for tip in tips:
        st.write("• " + tip)