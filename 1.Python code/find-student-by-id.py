import sqlite3
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

sql ="select * from students where student_id = ?"

student_id = input("Enter student id: ")
cursor.execute(sql, (student_id,))


student =cursor.fetchone()

print(student)