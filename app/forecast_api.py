import requests
import json
from datetime import datetime
from insert_to_mongo import insert_weather_data

API_KEY = "dfcf77a67b580253b92e43e4b2353e99"  # Replace with your OpenWeather API key
CITIES = ["Pune", "Delhi", "Mumbai", "Chennai", "Bengaluru"]

def fetch_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        record = {
            "city": city,
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": data["wind"]["speed"],
            "weather_main": data["weather"][0]["main"],
            "weather_desc": data["weather"][0]["description"],
            "timestamp_utc": datetime.utcnow()
        }
        print(f"✅ Data fetched for {city}: {record}")
        insert_weather_data(record)
    else:
        print(f"❌ Error fetching data for {city}: {data.get('message')}")

def run_etl():
    for city in CITIES:
        fetch_weather(city)

if __name__ == "__main__":
    run_etl()
