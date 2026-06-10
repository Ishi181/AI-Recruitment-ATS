import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root123",
    database="recruitment_db"
)

cursor = conn.cursor()

cursor.execute("""
SELECT candidate_id,
name,
experience
FROM candidates
ORDER BY experience DESC
LIMIT 10
""")

results = cursor.fetchall()

print("\nTop Candidates\n")

for row in results:
    print(row)