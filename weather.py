import os
import requests

API_KEY = os.getenv("API_KEY", "0f7d1611a2f3edfd5394c940457304ab")

REGIONS = {
    "mwanza": (-2.5164, 32.9175),
    "bukoba": (-1.3317, 31.8122),
    "musoma": (-1.5000, 33.8000)
}

def get_forecast(region, forecast_hours):
    if region not in REGIONS:
        return None

    lat, lon = REGIONS[region]
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "list" not in data:
        return None

    forecasts = data["list"]
    
    # Selecting the correct forecast index based on hours
    index = min(
        round(forecast_hours / 3),
        len(forecasts) - 1
    )

    return forecasts[index]