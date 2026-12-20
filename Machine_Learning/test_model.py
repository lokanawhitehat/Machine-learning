"""
Test script to verify the salary predictor model
"""

import sys
sys.path.insert(0, '/Users/sirilokana/Downloads/Machine_Learning')

import numpy as np
from salary_predictor import train_model, predict_salary
import joblib

print("=" * 60)
print("SALARY PREDICTION MODEL - TEST SUITE")
print("=" * 60)

# Train the model
print("\n[1] Training the model...")
model, location_encoder, training_data = train_model()

print("\n[2] Testing predictions with different scenarios...")
print("-" * 60)

# Test cases
test_cases = [
    (3, 'San Francisco', 6),
    (10, 'New York', 8),
    (15, 'Boston', 9),
    (2, 'Austin', 4),
    (20, 'Chicago', 10),
    (5, 'San Francisco', 7),
]

for years, location, skill in test_cases:
    print(f"\nTest: {years} years, {location}, Skill: {skill}/10")
    result = predict_salary(years, location, skill)
    print(result)

print("\n" + "=" * 60)
print("✅ All tests completed successfully!")
print("=" * 60)

# Check saved files
print("\n[3] Checking saved model files...")
try:
    loaded_model = joblib.load('salary_model.pkl')
    loaded_encoder = joblib.load('location_encoder.pkl')
    print("✅ Model files saved and loaded successfully")
    print(f"   - Model coefficients: {loaded_model.coef_}")
    print(f"   - Model intercept: {loaded_model.intercept_:.2f}")
    print(f"   - Locations: {loaded_encoder.classes_}")
except Exception as e:
    print(f"❌ Error loading model files: {e}")

print("\n[4] Ready to launch Gradio interface!")
print("    Run 'python salary_predictor.py' to start the web interface")
