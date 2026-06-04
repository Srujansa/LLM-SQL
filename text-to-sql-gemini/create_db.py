import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS STUDENT(
    NAME TEXT,
    CLASS TEXT,
    MARKS INTEGER
)
""")

students = [
    ("Krish", "Data Science", 90),
    ("Darius", "Data Science", 86),
    ("Sudhanshu", "Data Science", 100),
    ("Vikash", "DevOps", 50),
    ("Dipesh", "DevOps", 35)
]

cur.execute("DELETE FROM STUDENT")

cur.executemany(
    "INSERT INTO STUDENT VALUES (?, ?, ?)",
    students
)

conn.commit()
print("Database created successfully.")
conn.close()
