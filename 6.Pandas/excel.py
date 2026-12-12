import pandas as pd
students ={
    "name": ["Ravi", "Sita", "Kiran"],
    "course" :["Python","Java","Devops"],
    "marks":[80,90,75]
}
df = pd.DataFrame(students)
print(df)
df.to_excel("students.xlsx",index=False)
print("Excel created successfully")

df = pd.read_excel("students.xlsx")
print(df)
print(df.head())
print(df.tail(10))
print(df.info())
print(df.describe())
print(df.head(1))