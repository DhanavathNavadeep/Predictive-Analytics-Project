import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("sales_data.csv")

print("Dataset:")
print(df)

# Features and target
X = df[['Month']]
y = df['Sales']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\nModel Performance")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 2))

# Predict future months
future_months = pd.DataFrame({
    'Month': [13, 14, 15, 16, 17, 18]
})

future_predictions = model.predict(future_months)

print("\nFuture Predictions")
for month, sale in zip(future_months['Month'], future_predictions):
    print(f"Month {month}: {sale:.2f}")

# Visualization
plt.figure(figsize=(10,6))

plt.scatter(df['Month'], df['Sales'], label="Actual Data")

plt.plot(
    df['Month'],
    model.predict(X),
    linewidth=2,
    label="Regression Line"
)

plt.scatter(
    future_months['Month'],
    future_predictions,
    label="Future Forecast"
)

plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Sales Forecasting using Linear Regression")
plt.legend()

plt.show()