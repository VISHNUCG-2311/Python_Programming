from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load Iris Dataset
iris = load_iris()

# Input and Output
X = iris.data
y = iris.target

# Display Features
print("Features:")
print(X[:5])

# Display Target
print("\nTarget:")
print(y[:5])

# Display Flower Names
print("\nFlower Names:")
print(iris.target_names)

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data:", X_train.shape)
print("\nTesting Data:", X_test.shape)

# Create Machine Learning Model
model = DecisionTreeClassifier(random_state=42)

# Train Model
model.fit(X_train, y_train)

print("\nModel Training is completed")

# Predict Test Data
y_pred = model.predict(X_test)

print("\nActual Values:")
print(y_test)

print("\nPredicted Values:")
print(y_pred)

# Calculate Accuracy
accuracy = accuracy_score(y_test, y_pred) * 100

print("\nModel Accuracy:", accuracy, "%")

# New Flower Prediction
new_flower = [[4.2, 3.1, 2.4, 0.2]]

predict_new_flower = model.predict(new_flower)

print("\nNew Flower Prediction")
print(iris.target_names[predict_new_flower[0]])
