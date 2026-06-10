from flask import Flask, render_template, request, redirect, session
import pymysql
import os
from resume_matcher import calculate_match

app = Flask(__name__)

app.secret_key = "recruitment_system_secret"

# Resume Upload Folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "resumes")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ---------------- DASHBOARD ----------------

@app.route('/')
def home():

    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="root123",
        database="recruitment_db"
    )

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")
    total_candidates = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM jobs")
    total_jobs = cursor.fetchone()[0]

    cursor.execute("""
    SELECT candidate_id,
           name,
           experience
    FROM candidates
    ORDER BY experience DESC
    LIMIT 10
    """)

    candidates = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        total_candidates=total_candidates,
        total_jobs=total_jobs,
        candidates=candidates
    )


# ---------------- LOGIN ----------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "admin123":

            session['user'] = username

            return redirect('/')

        return """
        <h2>Invalid Login</h2>
        <a href='/login'>Try Again</a>
        """

    return render_template("login.html")


@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')


# ---------------- RESUME UPLOAD ----------------

@app.route('/upload', methods=['GET', 'POST'])
def upload_resume():

    if request.method == 'POST':

        file = request.files['resume']

        if file.filename == '':
            return "No file selected"

        save_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(save_path)

        return f"""
        <h2>Resume Uploaded Successfully!</h2>

        <p>{file.filename}</p>

        <br>

        <a href="/match">Check Resume Match Score</a>

        <br><br>

        <a href="/">Back to Dashboard</a>
        """

    return render_template("upload.html")


# ---------------- AI MATCH SCORE ----------------

@app.route('/match')
def match():

    score, matched_skills = calculate_match()

    html = f"""
    <html>
    <head>
        <title>Resume Match Result</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
              rel="stylesheet">
    </head>

    <body class="container mt-5">

        <h1>Resume Match Result</h1>

        <div class="card mt-4">
            <div class="card-body">

                <h2>Match Score: {score:.2f}%</h2>

                <h3 class="mt-4">Matched Skills</h3>

                <ul>
    """

    for skill in matched_skills:
        html += f"<li>{skill}</li>"

    html += """
                </ul>

                <a href="/" class="btn btn-primary">
                    Back to Dashboard
                </a>

            </div>
        </div>

    </body>
    </html>
    """

    return html


# ---------------- ADD JOB ----------------

@app.route('/jobs', methods=['GET', 'POST'])
def jobs():

    if request.method == 'POST':

        job_title = request.form['job_title']
        experience = request.form['experience']
        salary = request.form['salary']
        location = request.form['location']

        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="root123",
            database="recruitment_db"
        )

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO jobs
        (job_title, required_experience, salary, location)
        VALUES (%s,%s,%s,%s)
        """,
        (
            job_title,
            experience,
            salary,
            location
        ))

        conn.commit()
        conn.close()

        return """
        <h2>Job Added Successfully!</h2>
        <a href='/jobs'>Add Another Job</a>
        <br><br>
        <a href='/'>Back Dashboard</a>
        """

    return render_template("jobs.html")


# ---------------- APPLY FOR JOB ----------------

@app.route('/apply', methods=['GET', 'POST'])
def apply():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        job_title = request.form['job_title']

        score, matched_skills = calculate_match()

        if score >= 70:
            status = "Selected"
        else:
            status = "Rejected"

        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="root123",
            database="recruitment_db"
        )

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO applications
        (candidate_name,email,job_title,match_score,status)
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            name,
            email,
            job_title,
            score,
            status
        ))

        conn.commit()
        conn.close()

        return f"""
        <h2>Application Submitted Successfully!</h2>

        <h3>Match Score: {score:.2f}%</h3>

        <h3>Status: {status}</h3>

        <br>

        <a href="/">Back Dashboard</a>
        """

    return render_template("apply.html")


# ---------------- VIEW APPLICATIONS ----------------

@app.route('/applications')
def applications():

    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="root123",
        database="recruitment_db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT candidate_name,
           email,
           job_title,
           match_score,
           status
    FROM applications
    ORDER BY match_score DESC
    """)

    data = cursor.fetchall()

    conn.close()

    html = """
    <html>

    <head>

    <title>Applications</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
          rel="stylesheet">

    </head>

    <body class="container mt-5">

    <h1>Applications</h1>

    <table class="table table-bordered table-striped">

    <tr>
        <th>Name</th>
        <th>Email</th>
        <th>Job</th>
        <th>Match Score</th>
        <th>Status</th>
    </tr>
    """

    for row in data:

        badge = "success" if row[4] == "Selected" else "danger"

        html += f"""
        <tr>
            <td>{row[0]}</td>
            <td>{row[1]}</td>
            <td>{row[2]}</td>
            <td>{row[3]:.2f}%</td>
            <td>
                <span class="badge bg-{badge}">
                    {row[4]}
                </span>
            </td>
        </tr>
        """

    html += """
    </table>

    <a href="/" class="btn btn-primary">
        Back Dashboard
    </a>

    </body>
    </html>
    """

    return html


# ---------------- ANALYTICS ----------------

@app.route('/analytics')
def analytics():

    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="root123",
        database="recruitment_db"
    )

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")
    total_candidates = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM jobs")
    total_jobs = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM applications")
    total_applications = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(experience) FROM candidates")
    avg_experience = cursor.fetchone()[0]

    cursor.execute("""
    SELECT name
    FROM candidates
    ORDER BY experience DESC
    LIMIT 1
    """)

    result = cursor.fetchone()

    if result:
        top_candidate = result[0]
    else:
        top_candidate = "No Candidate"

    conn.close()

    return render_template(
        "analytics.html",
        total_candidates=total_candidates,
        total_jobs=total_jobs,
        total_applications=total_applications,
        avg_experience=round(avg_experience, 2),
        top_candidate=top_candidate
    )


if __name__ == "__main__":
    app.run(debug=True)