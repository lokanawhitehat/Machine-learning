
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Load employee data (example dataset)
data = pd.DataFrame({
    'years_of_experience': np.random.randint(1, 20, 1000),
    'salary': np.random.randint(30000, 120000, 1000),
    'satisfaction_score': np.random.uniform(1, 5, 1000),
    'work_hours': np.random.randint(35, 60, 1000),
    'promotion_last_5years': np.random.randint(0, 2, 1000),
    'churn': np.random.randint(0, 2, 1000)
})

# Prepare features and target
X = data[['years_of_experience', 'salary', 'satisfaction_score', 'work_hours', 'promotion_last_5years']]
y = data['churn']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f'Mean Squared Error: {mse:.4f}')
print(f'R2 Score: {r2:.4f}')

# Feature importance
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_
})
print("\nFeature Importance:")
print(feature_importance.sort_values(by='Coefficient', ascending=False))

# Visualize actual vs predicted values
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.5)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Churn')
plt.ylabel('Predicted Churn')
plt.title('Actual vs Predicted Employee Churn')
plt.tight_layout()
plt.show()
