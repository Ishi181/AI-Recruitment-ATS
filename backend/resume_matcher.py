import pdfplumber
import os

def calculate_match():

    job_skills = [
        "Python",
        "SQL",
        "Flask",
        "JavaScript",
        "Excel"
    ]

    resume_folder = "../resumes"

    pdf_files = [
        f for f in os.listdir(resume_folder)
        if f.endswith(".pdf")
    ]

    if not pdf_files:
        return 0, []

    pdf_path = os.path.join(
        resume_folder,
        pdf_files[0]
    )

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

    text = text.lower()

    matched_skills = []

    for skill in job_skills:

        if skill.lower() in text:
            matched_skills.append(skill)

    score = (
        len(matched_skills)
        / len(job_skills)
    ) * 100

    return score, matched_skills