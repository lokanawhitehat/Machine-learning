# Best hyperparameters 
best_params = {'max_depth': 15, 'min_samples_split': 2, 'n_estimators': 500}

# Train Random Forest model
from sklearn.ensemble import RandomForestRegressor
rf = RandomForestRegressor(**best_params)
rf.fit(X_train, y_train)

# Make predictions
y_pred = rf.predict(X_test)

# Evaluation metrics
from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MSE:", mse)
print("R2:", r2)

# Plots
import matplotlib.pyplot as plt

# Plot actual vs predicted
plt.scatter(y_test, y_pred)
plt.plot([y.min(), y.max()], [y.min(), y.max()], 'k--', lw=3)
plt.xlabel('Actual')
plt.ylabel('Predicted')
plt.show()

# Plot residuals
residuals = y_pred - y_test
plt.hist(residuals, bins=25) 
plt.xlabel("Prediction Error")
plt.ylabel("Count")
plt.show()