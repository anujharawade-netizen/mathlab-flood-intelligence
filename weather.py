"""Open-Meteo forecast adapter. Forecast is not a river or dam measurement."""
import requests

def get_forecast(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude":latitude,"longitude":longitude,
              "hourly":"precipitation","forecast_days":1,"timezone":"auto"}
    try:
        response = requests.get(url,params=params,timeout=8)
        response.raise_for_status()
        data = response.json()
        times = data.get("hourly",{}).get("time",[])
        rain = data.get("hourly",{}).get("precipitation",[])
        return {"ok":True,"source":"Open-Meteo forecast","classification":"FORECAST, not observed rainfall",
                "hours":times[:12],"precipitation_mm":rain[:12]}
    except requests.RequestException:
        return {"ok":False,"error":"Weather service unavailable. Use manual rainfall input.",
                "source":"Open-Meteo","classification":"No forecast retrieved"}
