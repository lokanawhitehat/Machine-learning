import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Sample retail data: Sales vs Advertising budget
data = {
    'Advertising_Budget': [10, 15, 20, 25, 30, 35, 40, 45, 50, 55],
    'Sales': [25, 30, 45, 50, 65, 70, 80, 85, 95, 100]
}

# Convert data to a DataFrame
df = pd.DataFrame(data)
df
# Define features (X) and target (y)
X = df[['Advertising_Budget']]
y = df['Sales']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Print model coefficients
print("Intercept:", model.intercept_)
print("Coefficient:", model.coef_[0])

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Squared Error:", mse)
print("R-squared:", r2)

# Visualize the results
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, model.predict(X), color='red', label='Regression Line')
plt.xlabel('Advertising Budget')
plt.ylabel('Sales')
plt.title('Simple Linear Regression: Sales vs Advertising Budget')
plt.legend()
plt.show()


import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Sample email data: Features (e.g., word counts) and labels (1 = spam, 0 = not spam)
data = {
    'Word_Frequency': [0.1, 0.3, 0.2, 0.8, 0.7, 0.05, 0.9, 0.4, 0.6, 0.02],
    'Spam': [0, 0, 0, 1, 1, 0, 1, 0, 1, 0]
}

# Convert data to a DataFrame
df = pd.DataFrame(data)

# Define features (X) and target (y)
X = df[['Word_Frequency']]
y = df['Spam']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Create and train the logistic regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)
class_report = classification_report(y_test, y_pred)

print("Accuracy:", accuracy)
print("Confusion Matrix:\n", conf_matrix)
print("Classification Report:\n", class_report)

# Example prediction
example = [[0.5]]  # Example word frequency
prediction = model.predict(example)
print("Prediction for example (0.5):", "Spam" if prediction[0] == 1 else "Not Spam")

