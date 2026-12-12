#a=10
#b=0
#result = a/b
#print(result)
#Chances of two types of error. 1.Syntax error, 2.Runtime / Exception
#Syntax : '('


try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result =a/b
    print(result)
except:
    print("Invalid Number Error")

#Multiple except
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a/b
    print("Result : ", result)

except ValueError as ve:
    print("Invalid Input : ", ve)

except ZeroDivisionError as ze:
    print("Division by zero : ", ze)

except Exception as e:
    print("Invalid Number Provided : ", e)

#else block

try:
    num1 = int(input("Enter first Number:"))
    num2 = int(input("Enter first Number:"))
    result = num1 / num2
except ZeroDivisionError as ze:
    print("Cannot divide by zero : ", ze)
else:
    print("Result : ", result)

#raise keyword

age = int(input("Enter your age: "))

if age>=18:
    print("Your old enough to vote")
else:
    raise Exception("Age must be 18 or above to vote")

