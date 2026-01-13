import pandas as pd
from xgboost import XGBRegressor
import joblib

# Load dataset
df = pd.read_csv("air_quality_health_dataset.csv")

features = [
    "AQI","PM2.5","PM10","NO2","SO2","CO","O3",
    "temperature","humidity","wind_speed","precipitation",
    "mobility_index","industrial_activity","vehicle_count",
    "construction_activity","population_density","green_cover_percentage"
]

X = df[features]
y = df["respiratory_admissions"]

model = XGBRegressor(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8
)

model.fit(X, y)

joblib.dump(model, "xgb_health_model.pkl")
print("XGBoost health model trained")
