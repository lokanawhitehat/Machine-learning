import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Sample data: Demographic and behavioral features with purchase labels (1 = purchased, 0 = not purchased)
data = {
    "Age": [22, 25, 47, 52, 46, 56, 23, 21, 57, 48],
    "Income": [15000, 18000, 50000, 52000, 45000, 60000, 17000, 16000, 61000, 58000],
    "Gender": [0, 1, 1, 0, 1, 0, 1, 0, 0, 1],  # 0 = Male, 1 = Female
    "Purchased": [0, 0, 1, 1, 1, 1, 0, 0, 1, 1]
}

# Convert the data into a DataFrame
df = pd.DataFrame(data)

# Features (X) and target variable (y)
X = df[["Age", "Income", "Gender"]]
y = df["Purchased"]

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a Decision Tree Classifier model
model = DecisionTreeClassifier(random_state=42)

# Train the model
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
print("Classification Report:\n", classification_report(y_test, y_pred))

# Predict whether a new person will purchase a product
new_person = [[30, 40000, 1]]  # Example: Age=30, Income=40000, Gender=Female
will_purchase = model.predict(new_person)
print(f"The person will {'purchase' if will_purchase[0] == 1 else 'not purchase'} the product.")