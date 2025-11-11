# src/pyspark_etl.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp

def main():
    spark = SparkSession.builder \
        .appName("WeatherAQI_ETL") \
        .config("spark.sql.parquet.compression.codec", "snappy") \
        .getOrCreate()

    raw_path = "data/raw"
    proc_path = "data/processed"

    # Example: read all weather CSVs
    df = spark.read.option("header", True).csv(f"{raw_path}/weather_*.csv")
    df = df.withColumn("timestamp_utc", to_timestamp(col("timestamp_utc")))
    # cast numeric columns
    df = df.withColumn("temp", col("temp").cast("double")) \
           .withColumn("humidity", col("humidity").cast("double"))

    df.write.mode("overwrite").parquet(f"{proc_path}/weather_parquet/")

    # For AQI
    aqi = spark.read.option("header",True).csv(f"{raw_path}/*aqi*.csv")
    aqi = aqi.withColumn("date", to_timestamp(col("date")))
    aqi.write.mode("overwrite").parquet(f"{proc_path}/aqi_parquet/")

    spark.stop()

if __name__ == "__main__":
    main()
