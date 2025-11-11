from pymongo import MongoClient
from datetime import datetime

def insert_weather_data(record):
    client = MongoClient("mongodb://localhost:27017/")
    db = client["weatherDB"]
    collection = db["weather_data"]

    # Add timestamp if missing
    record["timestamp"] = datetime.utcnow().isoformat()
    collection.insert_one(record)
    print(f"📦 Inserted data for {record['city']} into MongoDB.")


if __name__ == "__main__":
    # Example weather data records
    weather_records = [
        {"city": "Pune", "temp": 27.5, "humidity": 40, "pressure": 1012, "weather_main": "Clear"},
        {"city": "Delhi", "temp": 25.1, "humidity": 35, "pressure": 1011, "weather_main": "Haze"},
        {"city": "Mumbai", "temp": 30.0, "humidity": 70, "pressure": 1010, "weather_main": "Clouds"},
        {"city": "Chennai", "temp": 29.5, "humidity": 75, "pressure": 1009, "weather_main": "Rain"},
        {"city": "Bengaluru", "temp": 26.2, "humidity": 50, "pressure": 1013, "weather_main": "Clear"},
    ]

    print("🌦 Inserting sample weather data into MongoDB...\n")
    for record in weather_records:
        insert_weather_data(record)

    print("\n✅ All records inserted successfully!")
