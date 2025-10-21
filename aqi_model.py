import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

# Load dataset (ensure city_day.csv is in the same folder)
data = pd.read_csv('city_day.csv')
print("Data Loaded Successfully")
print(data.head())
print("\nColumns in Dataset:")
print(data.columns)

# Select relevant columns and drop NaNs
data = data[['PM2.5', 'PM10', 'NO2', 'CO', 'SO2', 'O3', 'AQI']].dropna()
print("\nAfter Cleaning:")
print(data.isnull().sum())
print("Rows remaining:", len(data))

# Features and target
X = data[['PM2.5', 'PM10', 'NO2', 'CO', 'SO2', 'O3']]
y = data['AQI']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)
print("\nModel Trained Successfully!")

# Evaluate model
y_pred = model.predict(X_test)
print("\nModel Evaluation:")
print("MAE:", round(mean_absolute_error(y_test, y_pred), 2))
print("MSE:", round(mean_squared_error(y_test, y_pred), 2))
print("R² Score:", round(r2_score(y_test, y_pred), 2))

# Save model
joblib.dump(model, "aqi_model.pkl")
print("\nModel saved as 'aqi_model.pkl'")

# Optional: quick test prediction
sample = [[55.0, 80.0, 20.0, 1.2, 10.0, 25.0]]
predicted = model.predict(sample)[0]
print(f"\nPredicted AQI for input {sample[0]} = {round(predicted, 2)}")
