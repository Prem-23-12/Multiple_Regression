
import pandas as pd

# Load dataset
data = pd.read_csv("data/student-mat.csv", sep=";")

# Select features
features = [
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2",
    "age",
    "Medu",
    "Fedu"
]

X = data[features]
y = data["G3"]

# Check missing values
print("Missing values in input features:")
print(X.isnull().sum())

print("\nMissing values in target:")
print(y.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", data.duplicated().sum())

# Check dataset dimensions
print("\nInput shape:", X.shape)
print("Target shape:", y.shape)

print("\nPreprocessing completed!")