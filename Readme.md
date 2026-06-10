# AI-Powered Recruitment & Applicant Tracking System (ATS)

## Project Overview

The AI-Powered Recruitment & Applicant Tracking System (ATS) is a web-based recruitment platform developed using Python, Flask, and MySQL. The system helps recruiters manage candidates, job postings, applications, and resume screening through automated skill matching and candidate ranking.

The project streamlines the hiring process by allowing recruiters to upload resumes, analyze candidate skills, calculate match scores, track applications, and view recruitment analytics.

---

## Features

### Recruiter Dashboard

- View total candidates
- View total jobs
- Access recruitment analytics
- Professional navigation interface

### Resume Management

- Upload resumes in PDF format
- Parse resume content automatically
- Extract skills from resumes

### AI-Based Skill Matching

- Compare resume skills with job requirements
- Calculate candidate-job match score
- Display matched skills

### Candidate Management

- Store candidate information in MySQL
- Rank candidates based on experience
- View top candidates

### Job Management

- Add new job openings
- Store job requirements
- Manage available positions

### Application Tracking

- Apply for jobs
- Store candidate applications
- Track application details

### Candidate Shortlisting

- Automatically shortlist candidates
- Selected: Match Score ≥ 70%
- Rejected: Match Score < 70%

### Recruitment Analytics

- Total Candidates
- Total Jobs
- Total Applications
- Average Candidate Experience
- Top Candidate Information

### Recruiter Authentication

- Recruiter Login
- Logout Functionality
- Session Management

---

## Technologies Used

### Frontend

- HTML5
- Bootstrap 5

### Backend

- Python
- Flask

### Database

- MySQL

### Libraries

- PyMySQL
- PDFPlumber
- OS Module

---

## Project Structure

```text
Recruitment-System/
│
├── backend/
│   ├── app.py
│   ├── generate_data.py
│   ├── parse_resume.py
│   ├── resume_matcher.py
│   ├── skill_match.py
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── analytics.html
│   │   ├── upload.html
│   │   ├── apply.html
│   │   ├── jobs.html
│   │   ├── login.html
│   │   └── navbar.html
│
├── resumes/
│
├── database/
│
└── README.md
```

---

## Database Tables

### candidates

| Column       | Type    |
| ------------ | ------- |
| candidate_id | INT     |
| name         | VARCHAR |
| email        | VARCHAR |
| phone        | VARCHAR |
| experience   | INT     |
| education    | VARCHAR |

### jobs

| Column              | Type    |
| ------------------- | ------- |
| job_id              | INT     |
| job_title           | VARCHAR |
| required_experience | INT     |
| salary              | INT     |
| location            | VARCHAR |

### applications

| Column         | Type    |
| -------------- | ------- |
| application_id | INT     |
| candidate_name | VARCHAR |
| email          | VARCHAR |
| job_title      | VARCHAR |
| match_score    | FLOAT   |
| status         | VARCHAR |

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Recruitment-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install flask
pip install pymysql
pip install pdfplumber
```

### Configure MySQL

Create a database:

```sql
CREATE DATABASE recruitment_db;
```

Import the required tables.

---

## Run Project

Navigate to backend folder:

```bash
cd backend
```

Start Flask server:

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

## Recruiter Login

Default Credentials:

```text
Username: admin
Password: admin123
```

---

## Future Enhancements

- Resume Download Feature
- Job-Specific Skill Matching
- Analytics Charts
- Email Notifications
- Candidate Recommendation System
- Machine Learning-Based Resume Ranking

---

## Learning Outcomes

This project demonstrates:

- Full Stack Web Development
- Database Design
- Flask Application Development
- Resume Parsing
- Recruitment Automation
- Authentication & Session Handling
- Candidate Analytics
- Applicant Tracking Systems (ATS)

---

## Author

**Ishi Singla**

Bachelor of Engineering (Computer Science Engineering)

Chandigarh University
