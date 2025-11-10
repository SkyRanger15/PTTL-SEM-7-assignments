import sqlite3

DB_FILE = "sql\Students.db"
connection = None

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()
print("DataBase created and connected to SQLite")

cursor.execute(
    """
CREATE TABLE IF NOT EXISTS students (
Std_id INTEGER PRIMARY KEY AUTOINCREMENT,
Std_name TEXT,
subject TEXT,
marks INTEGER
)
"""
)

student_to_insert = [
    ('Soumyajit Kha','CS',99),
    ('Tony Stark','CS',90),
    ('Gojo Satoru','Hindi',96),
    ('Kyujiro Rengoku','Hindi',29)
]

cursor.executemany("INSERT INTO students (Std_name , subject,marks) VALUES (?,?,?)",student_to_insert)
connection.commit()

cursor.execute("SELECT * FROM students")
student_records = cursor.fetchall()

for record in student_records:
    print(record)

cursor.execute("UPDATE students SET subject = 'English' WHERE subject = 'Hindi'")
connection.commit()
print("\n UPDATED RECORDS")

cursor.execute("SELECT * FROM students")
student_records = cursor.fetchall()

for record in student_records:
    print(record)


cursor.execute("DELETE FROM students WHERE Std_name = ? " , ('Kyujiro Rengoku',))
connection.commit()
print("\nRecord Deleted \n")

cursor.execute("SELECT * FROM students")
student_records = cursor.fetchall()

for record in student_records:
    print(record)

cursor.execute("SELECT COUNT(*) FROM students")
num_stds = cursor.fetchone()[0]
print(f"num of students: {num_stds}")

cursor.execute("SELECT AVG(marks) FROM students")
avg_marks = cursor.fetchone()[0]
print(f"Avg_marks : {avg_marks}")

cursor.execute("SELECT Std_name,marks  FROM students WHERE subject = 'CS' ORDER BY marks DESC  ")
student_records = cursor.fetchall()

for record in student_records:
    print(record)

cursor.execute("SELECT subject, AVG(marks) FROM students GROUP BY subject")
student_records = cursor.fetchall()

for record in student_records:
    print(record)