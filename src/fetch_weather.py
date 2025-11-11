# src/fetch_weather.py
import requests
import yaml
import os
import pandas as pd
from datetime import datetime
from time import sleep

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def load_config():
    with open(os.path.join(BASE_DIR, "config.yaml")) as f:
        return yaml.safe_load(f)

def fetch_city_weather(api_key, city, units="metric"):
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": units}
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def normalize_weather_json(j):
    return {
        "city": j.get("name"),
        "timestamp_utc": datetime.utcfromtimestamp(j.get("dt")),
        "temp": j["main"].get("temp"),
        "feels_like": j["main"].get("feels_like"),
        "pressure": j["main"].get("pressure"),
        "humidity": j["main"].get("humidity"),
        "wind_speed": j.get("wind", {}).get("speed"),
        "weather_main": j["weather"][0].get("main") if j.get("weather") else None,
        "weather_desc": j["weather"][0].get("description") if j.get("weather") else None,
        "raw": str(j)
    }

def main():
    cfg = load_config()
    api_key = cfg["openweathermap"]["api_key"]
    cities = cfg["fetch"]["cities"]
    out_dir = os.path.join(BASE_DIR, cfg["paths"]["raw_data"])
    os.makedirs(out_dir, exist_ok=True)

    rows = []
    for city in cities:
        try:
            j = fetch_city_weather(api_key, city, units=cfg["fetch"]["units"])
            rows.append(normalize_weather_json(j))
            sleep(1)  # polite pause
        except Exception as e:
            print(f"Failed for {city}: {e}")

    df = pd.DataFrame(rows)
    fname = f"weather_{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}.csv"
    out_path = os.path.join(out_dir, fname)
    df.to_csv(out_path, index=False)
    print("Saved:", out_path)

if __name__ == "__main__":
    main()
