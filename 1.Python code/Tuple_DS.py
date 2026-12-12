from List_DS import frontend

courses = ("Django", "Python", "CSS")
print(courses)
print(type(courses))

print(courses[0])
print(courses[-1])
print(courses[1:3])

course_list =list(courses)
print(course_list)
print(type(course_list))

numbers = (10,15,30,20,40,25)
print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

#numbers.sorted()
#print(numbers)
sorted_numbers = sorted(numbers)
print(sorted_numbers)

frontend = ("javascript", "Html", "CSS")
backend = ("Django", "Python", "Java")
fullstack = frontend + backend
print(fullstack)
