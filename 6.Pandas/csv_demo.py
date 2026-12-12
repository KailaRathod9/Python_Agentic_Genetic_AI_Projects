import pandas as pd

students ={
    "name": ["Ravi", "Sita", "Kiran"],
    "course" :["Python","Java","Devops"],
    "marks":[80,90,75]
}
df = pd.DataFrame(students)
print(df)

df.to_csv("students.csv", index=False)
print("studnets CSV created successfully")

df = pd.read_csv("students.csv")
print(df)