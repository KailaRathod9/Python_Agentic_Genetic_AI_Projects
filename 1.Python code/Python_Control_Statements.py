from Python_Operators import withdraw_amount

age =25
if age >= 18:
    print("You are old enough to vote")
    print("You can write n number of statements but maintain indentation")

print("End of statement")
print("Out of if")
print("End of statement")

#IF Else
age = int(input("Enter your age:"))
if age >= 18:
    print("You are old enough to vote")
else:
    print("You are not old enough to vote")

#if-elif-else   : For Multiple conditions

marks = int (input("Enter your marks:"))
if marks >= 90:
    print("A grade")
elif marks >= 75:
    print("B grade")
elif marks >= 60:
    print("C grade")
elif marks >= 35:
    print("Passs")
else:
    print("Fail")

# Nested If
username = "admin"
password = "admin123" #if admin12345
role ="Student"
if username == "admin" and password == "admin123":
    if role == "Student":
      print("Welcome Student Dashboard")
    elif role == "trainer":
        print("Welcome Trainer Dashboard")
else:
    print("Wrong username or password")


balance=5000
withdraw_amount = int(input("Enter your withdraw amount:"))

if balance > 0:
    if balance>=withdraw_amount:
        print("You have withdrawn your balance")
        print("Print remaining balance", balance)
else:
    print("Funds Not sufficient")

#Match Case
print("1. Add Student")
print("2. View Student")
print("3. Update Student")
print("4. Delete Student")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("Student Add Operation Selected")
    case 2:
        print("Student View Operation Selected")
    case 3:
        print("Student Update Operation Selected")
    case 4:
        print("Student Delete Operation Selected")
    case _:
        print("Invalid Choice")