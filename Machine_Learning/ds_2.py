from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

def rf_gridsearch(X, y, params, cv=5):
    
    # Create grid search object
    gs = GridSearchCV(
        estimator=RandomForestRegressor(),
        param_grid=params,
        scoring=['neg_mean_squared_error', 'r2'],
        cv=cv,
        refit='neg_mean_squared_error',
        return_train_score=True
    )
    
    # Run grid search
    gs.fit(X, y)
    
    # Best parameters
    best_params = gs.best_params_
    
    # Best CV score
    cv_results = gs.cv_results_
    mse = -cv_results['mean_test_neg_mean_squared_error'][gs.best_index_]
    r2 = cv_results['mean_test_r2'][gs.best_index_]
    
    print("Best MSE:", mse)
    print("Best R2:", r2) 
    print("Best params:", best_params)
    
    return gs

# Example usage
params = {
    'n_estimators': [100, 200, 500],
    'max_depth': [5, 8, 15],
    'min_samples_split': [2, 5, 10]
} 

gs = rf_gridsearch(X_train, y_train, params)