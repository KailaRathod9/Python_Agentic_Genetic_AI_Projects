import json

student = {
    "id": 101,
    "name": "Ravi",
    "course": "Python",
    "fee": 15000
}

print(type(student))

# --------------------------------
# Python Dictionary → JSON String
# --------------------------------

student_json = json.dumps(student)

print(student_json)
print(type(student_json))

# --------------------------------
# Python Dictionary → JSON File
# --------------------------------

with open("student.json", "w") as file:
    json.dump(student, file)

print("JSON file created successfully")

# --------------------------------
# JSON String → Python Dictionary
# --------------------------------

student = json.loads(student_json)

print(student)
print(type(student))

# --------------------------------
# JSON File → Python Dictionary
# --------------------------------

with open("student.json", "r") as file:
    student = json.load(file)

print(student)
print(type(student))