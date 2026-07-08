import sqlite3


def create_table():
    conn = sqlite3.connect("skillbridge.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        degree TEXT,
        email TEXT,
        career_interest TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()


def save_student(name, age, degree, email, career_interest,score):
    conn = sqlite3.connect("skillbridge.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO students
    (name, age, degree, email, career_interest,score)
    VALUES (?, ?, ?, ?, ?,?)
    """, (name, age, degree, email, career_interest,score))

    conn.commit()
    conn.close()