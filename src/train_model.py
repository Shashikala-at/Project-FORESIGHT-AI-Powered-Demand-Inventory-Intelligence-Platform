import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

print("=" * 60)
print("FORESIGHT - DEMAND FORECAST MODEL")
print("=" * 60)

# Load features
df = pd.read_csv("data/processed/foresight_features.csv")

# Select features
features = [
    "year",
    "month",
    "day",
    "day_of_week",
    "week",
    "quarter",
    "is_weekend",
    "promotion_active",
    "unit_price_x",
    "discount_pct",
    "stock_on_hand",
    "reorder_point",
    "safety_stock"
]

target = "quantity"

# Prepare data
X = df[features]
y = df[target]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print(f"Training Samples : {len(X_train)}")
print(f"Testing Samples  : {len(X_test)}")

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

print("\nTraining Random Forest...")
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Metrics
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5

print("\nModel Performance")
print("-" * 30)
print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")

# Save model
os.makedirs("models", exist_ok=True)

joblib.dump(
    model,
    "models/demand_forecast_model.pkl"
)

print("\nModel saved successfully!")
print("models/demand_forecast_model.pkl")