import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Sample historical data
experience = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
salary = np.array([30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000])

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(experience, salary, test_size=0.2, random_state=42)

# Create and train the linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Plot the results
plt.scatter(experience, salary, color='blue', label='Actual data')
plt.plot(experience, model.predict(experience), color='red', label='Regression line')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.title('Salary Prediction based on Experience')
plt.legend()
plt.show()

# Function to predict salary for a new employee
def predict_salary(years_of_experience):
    return model.predict([[years_of_experience]])[0]

# Example usage
new_employee_experience = 5.5
predicted_salary = predict_salary(new_employee_experience)
print(f"Predicted salary for an employee with {new_employee_experience} years of experience: ${predicted_salary:.2f}")

# Model evaluation
print(f"Model coefficient (slope): {model.coef_[0]:.2f}")
print(f"Model intercept: {model.intercept_:.2f}")
print(f"R-squared score: {model.score(experience, salary):.2f}")
