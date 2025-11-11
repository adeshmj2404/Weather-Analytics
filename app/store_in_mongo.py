from pymongo import MongoClient
import pandas as pd
import os

def store_in_mongo():
    # MongoDB connection
    client = MongoClient("mongodb://localhost:27017/")
    db = client["weather_analysis"]
    collection = db["weather_data"]

    # File path
    cleaned_file = os.path.join("..", "cleaned_data", "cleaned_weather_data.csv")

    # Check if file exists
    if not os.path.exists(cleaned_file):
        print("❌ Cleaned weather data file not found. Please run data_cleaning_hadoop.py first.")
        return

    # Read CSV
    df = pd.read_csv(cleaned_file)

    # Convert to dictionary
    data_dict = df.to_dict("records")

    # Insert into MongoDB
    if data_dict:
        collection.delete_many({})  # Clear old data
        collection.insert_many(data_dict)
        print(f"✅ Inserted {len(data_dict)} records into MongoDB (weather_data collection).")
    else:
        print("⚠️ No records found to insert.")

if __name__ == "__main__":
    print("🌤️ Storing cleaned data into MongoDB...")
    store_in_mongo()
    print("✅ MongoDB storage completed successfully!")
