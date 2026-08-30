import pandas as pd
import matplotlib.pyplot as plt

# Load employee data
df = pd.read_csv("sample kagle data.csv")

print("Employee Dataset")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

# Department-wise employee count
df["Department"].value_counts().plot(kind="bar")
plt.title("Department-wise Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Salary distribution
df["Salary_INR"].plot(kind="hist", bins=20)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()
