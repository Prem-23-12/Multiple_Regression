
import pandas as pd

# Load dataset
data = pd.read_csv("data/student-mat.csv", sep=";")

# Select input features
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

# Select target
y = data["G3"]

print("Selected Features:")
print(X.head())

print("\nTarget Variable:")
print(y.head())

print("\nInput Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nFeature Data Types:")
print(X.dtypes)
