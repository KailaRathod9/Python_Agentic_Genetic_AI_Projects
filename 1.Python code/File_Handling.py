import os

file = open('students.txt','r')
print(file.readline()) # Read single line

print(file.read(15))
print(file.readline()) # Read single line
file.close()

file = open('students.txt','w')
file.write("103-John\n") #Write mode override the data
file.write("104-Doe\n")
file.close()

file = open("students.txt", "a") #Append the data "a"

file.write("105-Cathy\n")
file.write("106-James\n")

file.close()
#Create text file
file = open("courses.txt", "a")
file.write("JAVA\n")
file.write("Python\n")
file.close()

if os.path.exists('students.txt'):
    print("Student file exists")
else:
    print("Student file does not exist")



os.mkdir("reports")

print("Folder created successfully") 