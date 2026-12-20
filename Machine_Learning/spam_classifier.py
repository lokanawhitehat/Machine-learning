# Logistic Regression to Classify Products Based on Price and Units Sold

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# Sample retail data
data = {
    'Product_Age_Months': [2, 4, 6, 8, 10, 12, 14, 16, 18, 20],
    'Units_Sold': [500, 480, 470, 450, 430, 420, 410, 400, 390, 380],
    'Marketing_Spend': [2000, 2100, 2200, 2300, 2400, 2500, 2600, 2700, 2800, 2900],
    'Price': [20, 19, 18, 17, 16, 15, 14, 13, 12, 11]
}

df = pd.DataFrame(data)

# Create a binary target: 1 if Price > 15 and Units_Sold > 450, else 0
df['High_Value'] = ((df['Price'] > 15) & (df['Units_Sold'] > 450)).astype(int)

# Features and target
X = df[['Price', 'Units_Sold']]
y = df['High_Value']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build Logistic Regression model
clf = LogisticRegression()
clf.fit(X_train, y_train)

# Predict on test set
y_pred = clf.predict(X_test)

# Evaluate model
print(classification_report(y_test, y_pred))

# Example: Classify a new product
new_product = pd.DataFrame({
    'Price': [16],
    'Units_Sold': [460]
})
prediction = clf.predict(new_product)
print("High Value Product:" if prediction[0] == 1 else "Low Value Product")