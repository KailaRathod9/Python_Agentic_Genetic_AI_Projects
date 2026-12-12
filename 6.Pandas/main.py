import pandas as pd

marks = pd.Series([10,20,30,40], index=["SB-1", "SB-2", "SB-3", "SB-3"])
print(marks)

courses = pd.Series(["Python","Java","Devops"], index=["c1","c2","c3"])
print(courses)
print(courses["c1"])

students ={
    "name": ["Ravi", "Sita", "Kiran"],
    "course" :["Python","Java","Devops"],
    "marks":[80,90,75]
}
df = pd.DataFrame(students)
print(df)
