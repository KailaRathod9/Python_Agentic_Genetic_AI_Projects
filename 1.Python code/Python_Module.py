import datetime
import keyword
import random
import matplotlib.pyplot as plt
import math as m
from math import sqrt,factorial

print(keyword.kwlist)

#print(random.randint(a:100000, b:9999999))

today = datetime.date.today()
now=datetime.datetime.now()
print(today)
print(now)

x=[1,2,3,4,5]
y=[10,20,30,40,50]
plt.plot(x,y)
plt.title("Simple Line Chart")
plt.xlabel("x Values")
plt.ylabel("y Values")
plt.show()

students =["Ravi","Kumar","Charran","Kam"]
marks =[75,85,90,80]

plt.bar(students,marks)

plt.title("Simple Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()

print(m.sqrt(5))
print(m.factorial(5))







