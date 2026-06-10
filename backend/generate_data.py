from faker import Faker
import pymysql

fake = Faker()

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root123",
    database="recruitment_db"
)

cursor = conn.cursor()

for i in range(20):
    cursor.execute("""
        INSERT INTO candidates
        (name,email,phone,experience,education)
        VALUES (%s,%s,%s,%s,%s)
    """,
    (
        fake.name(),
        fake.email(),
        str(fake.random_number(digits=10)),
        fake.random_int(0,10),
        "B.Tech"
    ))

conn.commit()

print("20 candidates inserted successfully!")