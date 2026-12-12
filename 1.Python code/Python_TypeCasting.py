#Type casting
a=input("Enter First Number:")
b=input("Enter Second Number :")

print(type(a))
print(type(b))

result=a+b

print("Result Before Typecasting:",result)

a=int(a)
b=int(b)
result=a+b
print("Result After Typecasting:",result)

course_name= "Python"
letters = list(course_name)
print(letters)

#Tuple type casting
numbers=[10,20,30,40,20]
result_tuple =tuple(numbers)
print(result_tuple)

#Set Type casting
numbers=[10,20,30,40,20]
numbers_set = set(numbers)
print(numbers_set)

#dict type casting
data =[("name","Ashok"),("course","Python")]
student=dict(data)
print(student)

