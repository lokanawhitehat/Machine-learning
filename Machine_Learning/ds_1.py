# Load libraries 
from sklearn.linear_model import LinearRegression, Lasso, Ridge
from sklearn.ensemble import RandomForestRegressor 
from xgboost import XGBRegressor
from sklearn.model_selection import cross_val_score

# Load data
X_train, X_test, y_train, y_test = train_test_split(X, y) 

# List of models
models = [
    LinearRegression(),
    Lasso(),
    Ridge(),
    RandomForestRegressor(),
    XGBRegressor() 
]

# Dictionary to store scores
scores = {}

# Evaluate each model 
for model in models:
   # Train and cross-validate the model
   scores[model.__class__.__name__] = cross_val_score(model, X_train, y_train, cv=5)
   
# Print scores
for model_name,score in scores.items():
   print(model_name,":",score.mean())

# Fit best model on full training data
best_model = XGBRegressor()
best_model.fit(X_train, y_train)

# Test score
print("Test score:", best_model.score(X_test, y_test))