# src/etl_clean.py
import os
import yaml
import pandas as pd
from dateutil import parser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

def load_config(): 
    with open(BASE_DIR / "config.yaml") as f:
        return yaml.safe_load(f)

def clean_weather_df(df):
    # ensure timestamps, drop duplicates, fill simple nulls
    df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"], utc=True, errors="coerce")
    df = df.drop_duplicates(subset=["city", "timestamp_utc"])
    # basic imputations
    df["temp"] = pd.to_numeric(df["temp"], errors="coerce")
    df["humidity"] = pd.to_numeric(df["humidity"], errors="coerce").ffill()
    return df

def clean_aqi_df(df):
    # Ensure proper datetime conversion
    if "Datetime" in df.columns:
        df["date"] = pd.to_datetime(df["Datetime"], errors="coerce")
    elif "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Convert numeric columns safely
    numeric_cols = ["PM2.5", "PM10", "NO", "NO2", "NOx", "NH3", "CO", "SO2", "O3"]
    for c in numeric_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    return df

def main():
    cfg = load_config()
    raw = Path(BASE_DIR / cfg["paths"]["raw_data"])
    proc = Path(BASE_DIR / cfg["paths"]["processed_data"])
    proc.mkdir(parents=True, exist_ok=True)

    # Process weather CSVs
    for f in raw.glob("weather_*.csv"):
        df = pd.read_csv(f)
        df = clean_weather_df(df)
        out = proc / (f.stem + ".parquet")
        df.to_parquet(out, index=False)
        print("Processed:", out)

    # Process AQI CSVs (any csv that contains 'aqi' in name)
    for f in raw.glob("*aqi*.csv"):
        print("Processing file:", f)
        # 🧠 Important: AQI file is tab-separated
        df = pd.read_csv(f, sep="\t")
        df = clean_aqi_df(df)
        out = proc / (f.stem + ".parquet")
        df.to_parquet(out, index=False)
        print("Processed:", out)

if __name__ == "__main__":
    main()
