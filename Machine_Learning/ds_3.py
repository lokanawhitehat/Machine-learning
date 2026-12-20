import numpy as np
# Best model hyperparameters
best_params = {'max_depth': 8, 'min_samples_split': 2, 'n_estimators': 200}

# Create Random Forest model with best hyperparameters
rf = RandomForestRegressor(**best_params)

# Train the model on full data
rf.fit(X_train, y_train)  

# Make predictions on test set
y_pred = rf.predict(X_test)

# Evaluate test set RMSE
from sklearn.metrics import mean_squared_error
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print("Test set RMSE:", rmse)

# Visualization
import matplotlib.pyplot as plt

# Plot actual vs predicted
fig, ax = plt.subplots()
ax.scatter(y_test, y_pred)
ax.plot([y.min(), y.max()], [y.min(), y.max()], 'k--', lw=3)
ax.set_xlabel('Actual')
ax.set_ylabel('Predicted')
plt.show()

# Plot residual errors
residuals = y_pred - y_test
plt.hist(residuals, bins=25)
plt.xlabel("Prediction Error")
plt.ylabel("Count")
plt.show()