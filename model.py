import joblib
from weather import get_forecast
from utils import prepare_features

# Load Model
model = joblib.load("fishermen_risk_model.pkl")

def predict_risk(region, hours):
    weather = get_forecast(region, hours)
    if weather is None:
        return None

    features = prepare_features(weather, region)
    prediction = model.predict(features)[0]

    labels = {
        0: "LOW",
        1: "MEDIUM",
        2: "HIGH"
    }

    return labels.get(prediction, "UNKNOWN")
