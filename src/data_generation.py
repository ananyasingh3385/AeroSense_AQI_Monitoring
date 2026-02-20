# src/data_generation.py

import os
import sys
import random
import pandas as pd

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
sys.path.append(PROJECT_ROOT)

from src.aqi_calculator import calculate_aqi


def simple_category(aqi):
    if aqi <= 100:
        return "Good"
    elif aqi <= 200:
        return "Moderate"
    else:
        return "Poor"


def generate_pollutants_for(category):
    """
    Strict pollutant ranges so AQI always matches the category.
    """
    if category == "Good":
        return {
            "pm25": random.uniform(5, 25),
            "pm10": random.uniform(10, 45),
            "co": random.uniform(0.2, 0.9),
            "no2": random.uniform(5, 35),
            "so2": random.uniform(2, 35),
            "o3": random.uniform(10, 45)
        }

    elif category == "Moderate":
        return {
            "pm25": random.uniform(35, 80),
            "pm10": random.uniform(60, 180),
            "co": random.uniform(1.2, 4),
            "no2": random.uniform(45, 150),
            "so2": random.uniform(45, 120),
            "o3": random.uniform(55, 160)
        }

    else:  # Poor
        return {
            "pm25": random.uniform(120, 250),
            "pm10": random.uniform(200, 400),
            "co": random.uniform(5, 10),
            "no2": random.uniform(160, 300),
            "so2": random.uniform(120, 250),
            "o3": random.uniform(170, 300)
        }


def generate_row(target_category, max_attempts=100):
    """
    Generates one row and retries until AQI matches target category.
    """
    for _ in range(max_attempts):
        pollutants = generate_pollutants_for(target_category)

        temperature = random.uniform(20, 40)
        humidity = random.uniform(30, 90)
        wind_speed = random.uniform(0.5, 6)
        pressure = random.uniform(990, 1030)

        aqi, _ = calculate_aqi(
            pollutants["pm25"],
            pollutants["pm10"],
            pollutants["co"],
            pollutants["no2"],
            pollutants["so2"],
            pollutants["o3"]
        )

        final_cat = simple_category(aqi)

        if final_cat == target_category:
            return {
                "temperature": round(temperature, 2),
                "humidity": round(humidity, 2),
                "pm25": round(pollutants["pm25"], 2),
                "pm10": round(pollutants["pm10"], 2),
                "co": round(pollutants["co"], 2),
                "no2": round(pollutants["no2"], 2),
                "so2": round(pollutants["so2"], 2),
                "o3": round(pollutants["o3"], 2),
                "wind_speed": round(wind_speed, 2),
                "pressure": round(pressure, 2),
                "aqi": int(round(aqi)),
                "category": final_cat
            }

    # fallback (very rare)
    return generate_row(target_category, max_attempts=300)


def generate_shuffle_mixed_dataset(
    file_path="data/sample_datasets/training_data.csv",
    total_rows=300
):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    # ✅ balanced counts
    good_count = total_rows // 3
    moderate_count = total_rows // 3
    poor_count = total_rows - good_count - moderate_count

    # ✅ create category list and shuffle
    categories = (["Good"] * good_count) + (["Moderate"] * moderate_count) + (["Poor"] * poor_count)
    random.shuffle(categories)

    dataset = []
    for cat in categories:
        dataset.append(generate_row(cat))

    df = pd.DataFrame(dataset)
    df.to_csv(file_path, index=False)

    print("✅ SHUFFLE MIXED Dataset Generated Successfully!")
    print(f"Total Rows: {total_rows}")
    print(f"🟢 Good: {good_count}")
    print(f"🟡 Moderate: {moderate_count}")
    print(f"🔴 Poor: {poor_count}")
    print("✅ Output order: Mixed like Good, Good, Poor, Moderate, ...")
    print(f"📁 Saved at: {file_path}")


if __name__ == "__main__":
    generate_shuffle_mixed_dataset()
