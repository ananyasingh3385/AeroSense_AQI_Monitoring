# iot_simulation/sensor_simulator.py

import random


def generate_sensor_data():
    return {
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(30, 90), 2),

        "pm25": round(random.uniform(10, 300), 2),
        "pm10": round(random.uniform(20, 400), 2),

        "co": round(random.uniform(0.2, 10), 2),    # mg/m3
        "no2": round(random.uniform(10, 200), 2),  # µg/m3
        "so2": round(random.uniform(5, 100), 2),   # µg/m3
        "o3": round(random.uniform(10, 200), 2),   # µg/m3

        "wind_speed": round(random.uniform(0.5, 6), 2),
        "pressure": round(random.uniform(990, 1030), 2),
    }
