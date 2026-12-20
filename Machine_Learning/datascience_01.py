import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

#df = pd.read_csv("../data/raw/daily-bike-share.csv")
df = pd.read_csv(r'C:/GenAI/Gen-AI-Project/data/raw/daily-bike-share.csv')
#Gen-AI-Project\data\raw\daily-bike-share.csv
df
X = df[['season', 'mnth', 'holiday', 'weekday', 'workingday', 'weathersit', 'temp', 'atemp', 'hum', 'windspeed']] 
y = df['rentals']

# List of categorical columns 
cat_cols = ["season", "yr", "mnth", "holiday", "weekday", "workingday", "weathersit"]
# Convert to categorical dtype  
X[cat_cols] = df[cat_cols].astype('category')
# Create dummy variables
X = pd.get_dummies(X, columns=cat_cols, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42)

model = LinearRegression()

model.fit(X_train, y_train) 
y_pred = model.predict(X_test)
print(y_pred)

r2_score(y_test, y_pred)
print(r2_score)


