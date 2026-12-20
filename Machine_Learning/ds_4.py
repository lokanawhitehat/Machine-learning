import pickle

# Train model on full data 
rf = RandomForestRegressor(**best_params) 
rf.fit(X_train, y_train)

# Save model 
pickle.dump(rf, open('../models/rf_bike_rental.pkl', 'wb')) 

# Load model
model = pickle.load(open('../models/rf_bike_rental.pkl', 'rb'))

# Make predictions
y_pred = model.predict(X_test) 