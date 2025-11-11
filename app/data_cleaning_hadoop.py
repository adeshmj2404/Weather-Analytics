import os
import subprocess
import pandas as pd

# ========== CONFIGURATION ==========
RAW_FILE = "../dataset/raw_weather_data.csv"
CLEANED_FILE = "../cleaned_data/cleaned_weather_data.csv"
HDFS_INPUT_DIR = "/weather/input"
HDFS_OUTPUT_DIR = "/weather/output"

# ========== STEP 1 — CLEAN LOCAL CSV USING PANDAS ==========
def clean_local_data():
    print("🧹 Cleaning local dataset using Pandas...")
    df = pd.read_csv(RAW_FILE)

    # Remove duplicates and nulls
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Round numeric columns
    for col in ["temp", "feels_like", "humidity", "pressure", "wind_speed"]:
        if col in df.columns:
            df[col] = df[col].round(2)

    os.makedirs("../cleaned_data", exist_ok=True)
    df.to_csv(CLEANED_FILE, index=False)
    print(f"✅ Cleaned file saved at {CLEANED_FILE}")

# ========== STEP 2 — MOVE TO HADOOP (SIMULATION / REAL) ==========
def push_to_hadoop():
    print("🚀 Uploading cleaned data to HDFS...")

    commands = [
        f"hdfs dfs -mkdir -p {HDFS_INPUT_DIR}",
        f"hdfs dfs -put -f {CLEANED_FILE} {HDFS_INPUT_DIR}"
    ]

    for cmd in commands:
        try:
            subprocess.run(cmd, shell=True, check=True)
            print(f"✅ Executed: {cmd}")
        except subprocess.CalledProcessError:
            print(f"⚠️ Command failed: {cmd}")

# ========== STEP 3 — RUN HADOOP MAPREDUCE JOB (SIMULATION) ==========
def run_hadoop_job():
    print("⚙️ Running Hadoop job (simulated preprocessing)...")

    # Simulate transformation
    os.makedirs("../cleaned_data", exist_ok=True)
    df = pd.read_csv(CLEANED_FILE)

    # Example transformation: calculate average temperature by city
    summary = df.groupby("city")[["temp", "humidity", "wind_speed"]].mean().reset_index()
    summary_file = "../cleaned_data/summary_weather_data.csv"
    summary.to_csv(summary_file, index=False)
    print(f"📊 Summary data generated at {summary_file}")

# ========== MAIN EXECUTION ==========
if __name__ == "__main__":
    print("🌦️ Starting Hadoop-based data cleaning pipeline...\n")
    clean_local_data()
    push_to_hadoop()
    run_hadoop_job()
    print("\n✅ Hadoop data cleaning pipeline completed successfully!")
