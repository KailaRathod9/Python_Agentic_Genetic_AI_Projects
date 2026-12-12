import sqlite3
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

sql= "select * from students"
cursor.execute(sql)
students = cursor.fetchall()
print(type(students))
for student in students:
    print(student)

conn.close()

