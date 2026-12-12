# def function_name():
    #statements

def greeting(name):
    print("Hello " + name)
greeting("Kaila, How is your shoulder?")
greeting("Cherry, How is your shoulder?")

#Indentation means space before that
#def keyword is used to define a function


#function with parameter
def greeting(name):
    print("Hello " + name)

greeting("Alex")
greeting("Cherry")

#Function with multiple parameters
def print_student_data(name, course):
    print("Student name is : " + name)
    print("Student course is : " + course)

print_student_data("Kaila", "Devops")

#Diff bw Parameter and Argument
def add(a, b):
    return a + b
print(add(1, 2))
print(add(1, 2))
#Above is returning so


def login():
    pass
print("completed")

#local variable example
def test():
    msg = "Hello World" # local varibale
    print(msg)
test()
# print(msg) : Cant access becoz outside function

#Global Variable : Declaring outside the function

text1 = "Welcome to Python"
def test1():
 print(text1)
test1()
print(text1)

#Nested Functions : Define one function inside another function

def outer():
    print("outer function")

    def inner():
        print("inner function")

        def inner2():
            print("inner function2")

        inner2()
    inner()
outer()

#We can go for nested functions, Ex: Generate bill reciept for student course payment
#In order to do these things we do fallowing operations
#validate_payment()
#calculate_balance
#genrate_reciept()

def add(a:int, b:int):
    return a + b
result = add(10, 20)
print(result)

result = add("Hi","Hello")
print(result)

#Note: add() function prmtrs and return type "data types" are just hint for developrs but not mandatory



