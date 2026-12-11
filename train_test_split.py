
import pandas as pd

from sklearn.model_selection import train_test_split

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
y = data["G3"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Display results
print("Original Dataset:", X.shape)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

print("\nTraining Target:", y_train.shape)
print("Testing Target:", y_test.shape)

print("\nTrain-test split completed!")