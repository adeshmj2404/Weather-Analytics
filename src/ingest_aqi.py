# src/ingest_aqi.py
import os, pandas as pd
from datetime import datetime

RAW_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")

def main():
    # Put your csv in data/raw folder, e.g. aqi_india_sample.csv
    fname = "aqi_india_sample.csv"
    path = os.path.join(RAW_DIR, fname)
    df = pd.read_csv(path, parse_dates=["date"])  # change date column name if needed
    print(df.head())
    print("rows:", len(df))

if __name__ == "__main__":
    main()
