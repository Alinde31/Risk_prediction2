import pandas as pd

# Must match training encoding
ZONE_MAP = {
    "mwanza": 0,
    "bukoba": 1,
    "musoma": 2
}

def prepare_features(weather, region):
    temperature = weather["main"]["temp"]
    humidity = weather["main"]["humidity"]
    pressure = weather["main"]["pressure"]
    wind_speed = weather["wind"]["speed"]
    wind_direction = weather["wind"].get("deg", 0)
    visibility = weather.get("visibility", 10000) / 1000

    rainfall = 0
    if "rain" in weather:
        rainfall = weather["rain"].get("3h", 0)

    timestamp = pd.to_datetime(weather["dt_txt"])
    hour = timestamp.hour
    month = timestamp.month
    dayofweek = timestamp.dayofweek

    zone_encoded = ZONE_MAP[region]
    wind_avg_3h = wind_speed
    temp_avg_3h = temperature
    rain_avg_3h = rainfall
    pressure_change = 0

    features = pd.DataFrame({
        "temperature_C": [temperature],
        "humidity": [humidity],
        "pressure_hPa": [pressure],
        "wind_direction": [wind_direction],
        "visibility_km": [visibility],
        "hour": [hour],
        "month": [month],
        "dayofweek": [dayofweek],
        "wind_avg_3h": [wind_avg_3h],
        "temp_avg_3h": [temp_avg_3h],
        "rain_avg_3h": [rain_avg_3h],
        "pressure_change": [pressure_change],
        "zone_encoded": [zone_encoded]
    })

    return features