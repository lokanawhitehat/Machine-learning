import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Specify the file path
file_path = "../data/raw/daily-bike-share.csv"

# Read the CSV file into a DataFrame
df = pd.read_csv(file_path)

# Sample data
#data = {
#    "season": [1, 2, 3, 4, 1],
#    "yr": [0, 1, 0, 1, 0],
#    "mnth": [1, 2, 3, 4, 5],
#    "holiday": [0, 0, 1, 0, 1],
#    "weekday": [0, 1, 2, 3, 4],
#    "workingday": [1, 0, 1, 0, 1],
#    "weathersit": [1, 2, 3, 1, 2]
#}

#df = pd.DataFrame(data)

# Select features and target variable
X = df[['season', 'yr', 'mnth', 'holiday', 'weekday', 'workingday', 'weathersit', 'temp', 'atemp', 'hum', 'windspeed']]
y = df['rentals']

# Columns to convert to categorical
columns_to_convert = ["season", "yr", "mnth", "holiday", "weekday", "workingday", "weathersit"]

X[columns_to_convert] = df[columns_to_convert].astype("category")
# Create dummy variables
X = pd.get_dummies(
    X, 
    columns=["season", "yr", "mnth", "holiday", "weekday", "workingday", "weathersit"])

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

# Create and train the linear regression model
model = LinearRegression()
model.fit(X_train, y_train)
test_score = model.score(X_test,y_test) 
print("R2 value = ", test_score)
