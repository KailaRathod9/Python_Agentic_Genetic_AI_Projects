
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]

sales = [100, 15000, 12000, 20000]

#plt.plot(months, sales)

plt.plot(months, sales, marker = "o", linestyle = "--", color="red")

plt.title("Monthly Sales Report")
plt.xlabel("Month")
plt.ylabel("Sales Amount")

plt.show()

courses = ["Python", "Java", "DevOps", "AWS"]
student_enrollments = [50, 40, 30, 35]

#plt.bar(courses, student_enrollments)
plt.barh(courses, student_enrollments)

plt.title("Course Enrollment Report")
plt.xlabel("Course")
plt.ylabel("Student Enrollments")

plt.show()

#====================================#
courses = ["Python", "Java", "DevOps", "AWS"]
students = [50, 40, 30, 35]

plt.pie(students, labels = courses, autopct="%1.1f%%")

plt.title("Course Enrollment Share")

plt.show()


#================================================
#Students Study Hours Report using scatter

#================================================

import matplotlib.pyplot as plt

study_hours = [1, 2, 3, 4, 5]
marks = [35, 45, 60, 75, 90]

plt.scatter(study_hours, marks)

plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.grid()

plt.show()


#======================================================
#Course wise Enrollments Comparision Chart using plot
#======================================================

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]

python_sales = [10000, 15000, 12000, 18000]
java_sales = [8000, 12000, 25000, 14000]

plt.plot(months, python_sales, marker="o", label = "Python")
plt.plot(months, java_sales, marker="o", label = "Java")

plt.title("Course Sales Comparison")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()
plt.grid()

plt.show()