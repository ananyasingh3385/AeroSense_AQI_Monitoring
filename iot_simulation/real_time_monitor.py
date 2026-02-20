# iot_simulation/real_time_monitor.py

import time
import pandas as pd
from src.aqi_calculator import calculate_aqi


def simple_category(aqi):
    if aqi <= 100:
        return "Good"
    elif aqi <= 200:
        return "Moderate"
    else:
        return "Poor"


def emoji_and_color(category):
    if category == "Good":
        return "🟢", "\033[92m"   # green
    elif category == "Moderate":
        return "🟡", "\033[93m"   # yellow
    else:
        return "🔴", "\033[91m"   # red


def colored_aqi_line(aqi, category):
    emoji, color = emoji_and_color(category)
    reset = "\033[0m"
    return f"{color}{emoji} AQI={aqi} | Category={category}{reset}"


def start_live_monitoring_from_csv(csv_path="data/sample_datasets/training_data.csv", interval=2, samples=10):
    print("\n📡 LIVE AQI MONITORING STARTED (AeroSense) [CSV MODE]")
    print(f"📁 Dataset: {csv_path}")
    print(f"⏱ Interval: {interval}s | Samples: {samples}\n")

    df = pd.read_csv(csv_path)

    # ✅ shuffle for mixed order every time
    df = df.sample(frac=1).reset_index(drop=True)

    # ✅ limit by samples
    df = df.head(samples)

    for i, row in enumerate(df.itertuples(index=False), start=1):
        # Get values from CSV
        temperature = float(row.temperature)
        humidity = float(row.humidity)

        pm25 = float(row.pm25)
        pm10 = float(row.pm10)
        co = float(row.co)
        no2 = float(row.no2)
        so2 = float(row.so2)
        o3 = float(row.o3)

        wind_speed = float(row.wind_speed)
        pressure = float(row.pressure)

        # AQI Calculation
        aqi_value, sub_indexes = calculate_aqi(pm25, pm10, co, no2, so2, o3)
        category = simple_category(aqi_value)

        print(f"--- Sample {i} ---")
        print(f"Temp={temperature}°C | Humidity={humidity}% | Wind={wind_speed}m/s | Pressure={pressure}hPa")
        print(f"PM2.5={pm25} | PM10={pm10} | CO={co} | NO2={no2} | SO2={so2} | O3={o3}")
        print("Sub-Indexes:", sub_indexes)

        print(colored_aqi_line(aqi_value, category))
        print()

        time.sleep(interval)


if __name__ == "__main__":
    start_live_monitoring_from_csv(samples=10, interval=2)
