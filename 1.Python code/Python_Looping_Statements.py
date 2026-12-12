#For loop
from itertools import count

for i in range(10):
    print(i)
    print("Range method is used to generate sequence of numbers")

#range() function syntax:
for i in range(10,25,3):
    print(i)

#for loop with string
name = "Kailash"
for ch in name:
    print(ch)

# for loop with List
students = ["Ashok", "Ram", "John"]
for student in students:
    print(student)

# for loop with Tuple
courses = ("JAVA", "Python", "AI")
for course in courses:
    print(course)

# for loop with Set
places = {"Hyd", "Banglore", "Pune"}
for place in places:
    print(place)

#for loop with dictionary
student = {
    "id" : 101,
    "name" : "Ashok",
    "gender" : "Male"
}

for key in student:
    print(key, "--", student[key])


# Cart Price for items
cart_prices = [500, 300, 1200, 750]
total = 0
for price in cart_prices:
    total += price

print(total)

#While loop
count=1
while count <=5:
    print(count)
    count+=1

#Jumping statements
for i in range(1,11):
    if i==14:
        print(i)

students = ["Raju", "john", "Steve", "Ashok", "Rani"]
search_name  = "Ashok"

for student in students:
    print("Checking :", student)
    if search_name == student:
        print("Student Found :", student)
        break

for i in range(1, 11):
    if i == 5:
        continue
    print(i)

students = [
    {"name": "Ravi", "marks": 80},
    {"name": "Kiran", "marks": 30},
    {"name": "Sita", "marks": 90}
]

for student in students:
    if student["marks"] < 35:
        continue
    print("Certificate Sent for :", student["name"])