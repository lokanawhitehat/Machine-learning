import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

# Create sample data
np.random.seed(42)
n_samples = 1000

data = {
    'age': np.random.normal(35, 10, n_samples),
    'income': np.random.normal(60000, 20000, n_samples),
    'time_spent_website': np.random.normal(30, 15, n_samples),
    'items_viewed': np.random.poisson(10, n_samples),
    'previous_purchases': np.random.poisson(3, n_samples),
    'email_engagement_rate': np.random.beta(2, 5, n_samples)
}

df = pd.DataFrame(data)

# Generate target variable (purchase_made) based on feature relationships
def generate_purchase_probability(row):
    prob = (
        0.3 * (row['income'] > 60000) +
        0.2 * (row['time_spent_website'] > 30) +
        0.2 * (row['items_viewed'] > 10) +
        0.2 * (row['previous_purchases'] > 3) +
        0.1 * (row['email_engagement_rate'] > 0.3)
    )
    return np.random.binomial(1, prob)

df['purchase_made'] = df.apply(generate_purchase_probability, axis=1)

# Split features and target
X = df.drop('purchase_made', axis=1)
y = df['purchase_made']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train decision tree model
dt_model = DecisionTreeClassifier(max_depth=5, random_state=42)
dt_model.fit(X_train, y_train)

# Make predictions
y_pred = dt_model.predict(X_test)

# Print results
print("Decision Tree Model Performance Metrics:")
print("-----------------------")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Feature importance
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': dt_model.feature_importances_
})
print("\nFeature Importance:")
print(feature_importance.sort_values('Importance', ascending=False))

# Visualize decision tree
plt.figure(figsize=(20,10))
plot_tree(dt_model, feature_names=X.columns, class_names=['No Purchase', 'Purchase'], 
          filled=True, rounded=True)
plt.savefig('decision_tree_visualization.png')

# Sample prediction for a new customer
new_customer = pd.DataFrame({
    'age': [30],
    'income': [75000],
    'time_spent_website': [45],
    'items_viewed': [15],
    'previous_purchases': [5],
    'email_engagement_rate': [0.4]
})

purchase_probability = dt_model.predict_proba(new_customer)[0][1]
print(f"\nPrediction for new customer:")
print(f"Probability of purchase: {purchase_probability:.2%}")
