# src/prediction.py

from src.aqi_calculator import calculate_aqi


def simple_category(aqi):
    if aqi <= 100:
        return "Good"
    elif aqi <= 200:
        return "Moderate"
    else:
        return "Poor"


def category_emoji(category):
    if category == "Good":
        return "🟢"
    elif category == "Moderate":
        return "🟡"
    else:
        return "🔴"


def colored_aqi_line(aqi, category):
    emoji = category_emoji(category)

    if category == "Good":
        return f"\033[92m{emoji} AQI={aqi} | Category={category}\033[0m"
    elif category == "Moderate":
        return f"\033[93m{emoji} AQI={aqi} | Category={category}\033[0m"
    else:
        return f"\033[91m{emoji} AQI={aqi} | Category={category}\033[0m"


def manual_aqi_prediction():
    print("\n🔢 MANUAL AQI CALCULATION (Multi-Parameter)")

    temperature = float(input("Temperature (°C): "))
    humidity = float(input("Humidity (%): "))

    pm25 = float(input("PM2.5 (µg/m³): "))
    pm10 = float(input("PM10 (µg/m³): "))

    co = float(input("CO (mg/m³): "))
    no2 = float(input("NO2 (µg/m³): "))
    so2 = float(input("SO2 (µg/m³): "))
    o3 = float(input("O3 (µg/m³): "))

    wind_speed = float(input("Wind Speed (m/s): "))
    pressure = float(input("Pressure (hPa): "))

    aqi_value, sub_indexes = calculate_aqi(pm25, pm10, co, no2, so2, o3)
    category = simple_category(aqi_value)

    print("\n--- INPUT VALUES ---")
    print(f"Temperature={temperature}°C | Humidity={humidity}% | Wind={wind_speed}m/s | Pressure={pressure}hPa")
    print(f"PM2.5={pm25} | PM10={pm10} | CO={co} | NO2={no2} | SO2={so2} | O3={o3}")

    print("\nSub-Indexes:", sub_indexes)
    print(colored_aqi_line(aqi_value, category))
