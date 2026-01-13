import joblib
import pandas as pd

model = joblib.load("xgb_health_model.pkl")

FEATURES = [
    "AQI","PM2.5","PM10","NO2","SO2","CO","O3",
    "temperature","humidity","wind_speed","precipitation",
    "mobility_index","industrial_activity","vehicle_count",
    "construction_activity","population_density","green_cover_percentage"
]

def predict_respiratory_risk(data):
    X = pd.DataFrame([data])[FEATURES]
    return model.predict(X)[0]
