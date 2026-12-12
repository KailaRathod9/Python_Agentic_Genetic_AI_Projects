from email.policy import default

student = {
    "name": "Ravi",
    "age": 25,
    "course" : "Python",
}

print(student)
#print(student["name1"])
print(student.get("name"))
print(student.get("age1"))

#print(student.get(key:"city",default:"Hyderabad"))

print(student.keys())
print(student.values())
print(student.update({"gender":"male"}))
print(student)

for key,value in student.items():
    print(key,"======",value)

students = {
    "s1" : {
        "name" : "Ravi",
    "age" : 25,
    "course" : "Python",
},
"s2" : {
    "name" : "Raj",
    "age" : 24,
    "course" : "Rest APi",

},

}
print(students)