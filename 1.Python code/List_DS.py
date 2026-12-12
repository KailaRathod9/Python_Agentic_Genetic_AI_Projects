#list creation
courses = ["JAVA","Python","PHP","C++","Ruby"]
for course in courses:
    print(course, "Iteration done")

print(courses[0])
print(courses[-1])
print(type(courses))

#Slicing
numbers = [1,2,3,4,5,6,7,8,9,1,8]
print(numbers[1:4])  #start is inclusive, end is exclusive
print(numbers[2:4])
print(numbers[:4])
print(numbers[::2])
print(numbers[::-1])
print(numbers[::-2])
print(numbers[::-2][::-1])
print(numbers[::-1][::-1])
print(numbers[::-2][::-1][::-1])
print(numbers[1:])
print(numbers[1:-1])
print(numbers[-1])
print(numbers[::-7])
print(numbers[:-2])


#LIST OPERATIONS

courses = ["JAVA","Python","PHP","C++","Ruby"]
courses.append("Devops")

courses.insert(2, "Gen AI")

print(courses)

frontend = ["HTML", "CSS"]
backend = ["Python", "Django"]
frontend.extend(backend)
print(frontend)

courses.remove("JAVA")
print(courses)

courses.pop()  # last ele removed
print(courses)


courses.clear()
print(courses)

courses = ["Python", "Java", "DevOps"]
del courses[1]
print(courses)

print(len(courses))

numbers = [1, 3, 6, 9, 2]
print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

numbers.sort(reverse=True)
print(numbers)