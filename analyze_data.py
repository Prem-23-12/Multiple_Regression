import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/student-mat.csv" , sep = ";")

print("Numerical Columns:")
print(data.select_dtypes(include=["int64", "float64"]).columns.tolist())

# Categorical columns
print("\nCategorical Columns:")
print(data.select_dtypes(include=["object"]).columns.tolist())

# Dataset shape
print("\nDataset Shape:", data.shape)

# Missing values
print("\nTotal Missing Values:", data.isnull().sum().sum())

# Target variable distribution
print("\nFinal Grade (G3) Statistics:")
print(data["G3"].describe())

# Unique values in target
print("\nUnique Final Grades:")
print(sorted(data["G3"].unique()))


plt.hist(data["G3"], bins=10, edgecolor="black")

plt.xlabel("Final Grade")
plt.ylabel("Number of Students")
plt.title("Distribution of Final Student Grades")

plt.show()