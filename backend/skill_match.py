import pdfplumber

job_skills = [
    "Python",
    "SQL",
    "JavaScript",
    "Excel",
    "Flask"
]

pdf_path = "../resumes/22BCS15536_ishisingla.pdf"

with pdfplumber.open(pdf_path) as pdf:

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

resume_text = text.lower()

matched_skills = []

for skill in job_skills:

    if skill.lower() in resume_text:
        matched_skills.append(skill)

score = (len(matched_skills) / len(job_skills)) * 100

print("\nResume Match Score")

print(f"\nScore: {score:.2f}%")

print("\nMatched Skills:")

for skill in matched_skills:
    print(skill)