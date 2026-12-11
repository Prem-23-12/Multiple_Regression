import pandas as pd 

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = pd.read_csv("data/student-mat.csv" , sep = ";")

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

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Display model information
print("Model Training Completed!")

print("\nNumber of Training Records:", len(X_train))
print("Number of Testing Records:", len(X_test))

print("\nModel Coefficients:")
for feature, coefficient in zip(features, model.coef_):
    print(f"{feature}: {coefficient:.4f}")

print("\nIntercept:", model.intercept_)