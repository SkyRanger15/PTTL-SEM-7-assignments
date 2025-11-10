import sqlite3
import os

DB_FILE = "SQLconnector\main.pySQLconnector\students.db"
connection = None

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()
print("Database created and connected to SQLite.")

cursor.execute("""
CREATE TABLE students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    major TEXT,
    enrollment_year INTEGER
)""")
print("Table 'students' created.")

students_to_insert = [
    ('Alice', 'Smith', 'Computer Science', 2022),
    ('Bob', 'Johnson', 'Mechanical Engineering', 2021),
    ('Charlie', 'Brown', 'Physics', 2022),
    ('Diana', 'Prince', 'History', 2023)
]
cursor.executemany("INSERT INTO students (first_name, last_name, major, enrollment_year) VALUES (?, ?, ?, ?)", students_to_insert)
connection.commit()
print("Records inserted.")

print("Computer Science majors:")
cursor.execute("SELECT student_id, first_name FROM students WHERE major = ?", ('Computer Science',))
for record in cursor.fetchall():
    print(record)

cursor.execute("UPDATE students SET major = ? WHERE first_name = ?", ('Aerospace Engineering', 'Bob'))
connection.commit()
print("\nRecord updated.")

cursor.execute("DELETE FROM students WHERE first_name = ?", ('Charlie',))
connection.commit()
print("Record deleted.")

print("\n--- Final Table ---")
cursor.execute("SELECT * FROM students")
for record in cursor.fetchall():
    print(record)

