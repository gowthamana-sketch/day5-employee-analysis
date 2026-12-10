
import pandas as pd
import numpy as np

np.random.seed(42)

names = [
    "Arun", "Kumar", "Priya", "Divya", "Rahul",
    "Sneha", "Vijay", "Anitha", "Karthik", "Meena",
    "Ajay", "Deepa", "Ravi", "Nisha", "Suresh",
    "Kavya", "Manoj", "Pooja", "Sanjay", "Lakshmi",
    "Gokul", "Swetha", "Hari", "Preethi", "Vimal",
    "Keerthi", "Dinesh", "Aishwarya", "Bala", "Ramya",
    "Surya", "Janani", "Mohan", "Shalini", "Prakash",
    "Harini", "Naveen", "Geetha", "Ramesh", "Monica",
    "Saravanan", "Indhu", "Kiran", "Sowmiya", "Ashok",
    "Lavanya", "Sathish", "Revathi", "Vasanth", "Abinaya"
]

departments = ["IT", "HR", "Finance", "Sales", "Marketing"]

df = pd.DataFrame({
    "employee_id": range(1001, 1051),
    "name": names,
    "age": np.random.randint(22, 46, 50),
    "department": np.random.choice(departments, 50),
    "salary": np.random.randint(20000, 100001, 50),
    "experience": np.random.randint(1, 21, 50),
    "joining_date": pd.date_range(
        start="2021-01-01", periods=50, freq="45D"
    )
})

df.to_csv("data/employees.csv", index=False)

print("Employee dataset created successfully!")
print("Total employees:", len(df))
print(df.head(10))
