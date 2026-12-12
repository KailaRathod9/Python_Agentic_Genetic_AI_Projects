import mysql.connector

# --------------------------------
# 1. CONNECT TO MYSQL
# --------------------------------

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_db"
)

print("MySQL connected successfully!")

# --------------------------------
# 2. CREATE CURSOR
# --------------------------------

cursor = connection.cursor()

# --------------------------------
# 3. CREATE DATABASE
# --------------------------------

cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")

print("Database checked/created successfully!")

# --------------------------------
# 4. SELECT DATABASE
# --------------------------------

cursor.execute("USE student_db")

# --------------------------------
# 5. CREATE TABLE
# --------------------------------

create_table_sql = """
CREATE TABLE IF NOT EXISTS student (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    student_email VARCHAR(150) NOT NULL,
    student_course VARCHAR(100) NOT NULL,
    student_free INT NOT NULL
)
"""

cursor.execute(create_table_sql)

print("Student table created successfully!")

# --------------------------------
# 6. TAKE INPUT FROM TERMINAL
# --------------------------------

student_id = int(input("Enter student ID: "))
student_name = input("Enter student name: ")
student_email = input("Enter student email: ")
student_course = input("Enter student course: ")
student_free = int(input("Enter student free (0/1): "))

# --------------------------------
# 7. INSERT DATA
# --------------------------------

insert_sql = """
INSERT INTO student
(student_id, student_name, student_email, student_course, student_free)
VALUES (%s, %s, %s, %s, %s)
"""
#for one record add manually
# student_data = (
#     student_id,
#     student_name,
#     student_email,
#     student_course,
#     student_free
# )
#
# cursor.execute(insert_sql, student_data)

students = [
    (1, "Kaila", "kaila@gmail.com", "Java", 1),
    (2, "Rahul", "rahul@gmail.com", "Python", 0),
    (3, "Priya", "priya@gmail.com", "React", 1),
    (4, "Ravi", "ravi@gmail.com", "Spring Boot", 0),
    (5, "Suresh", "suresh@gmail.com", "AWS", 1),
    (6, "Anil", "anil@gmail.com", "Docker", 0),
    (7, "Sneha", "sneha@gmail.com", "Kafka", 1),
    (8, "Pavan", "pavan@gmail.com", "Microservices", 0)
]

cursor.executemany(insert_sql, students)

# --------------------------------
# 8. COMMIT
# --------------------------------

connection.commit()
# Fetch all students
select_sql = "SELECT * FROM student"

cursor.execute(select_sql)

records = cursor.fetchall()

# Iterate over records
for record in records:
    print(record)

print("Student inserted successfully!")

# --------------------------------
# 9. CLOSE
# --------------------------------


cursor.close()
connection.close()

print("MySQL connection closed.")