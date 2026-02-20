from iot_simulation.sensor_simulator import stream_from_dataset
from src.prediction import predict_aqi

def start_monitoring(source="dataset"):
    print("\n📡 LIVE AQI MONITORING STARTED\n")

    if source == "dataset":
        stream = stream_from_dataset()
    else:
        print("❌ Invalid source")
        return

    for temp, hum, pm25 in stream:
        aqi, status, color = predict_aqi(temp, hum, pm25)

        symbol = "🟢" if color == "GREEN" else "🟡" if color == "YELLOW" else "🔴"

        print(f"Temperature: {temp:.1f} °C")
        print(f"Humidity   : {hum:.1f} %")
        print(f"PM2.5      : {pm25:.1f} µg/m³")
        print(f"{symbol} AQI: {aqi:.2f} | {status}")
        print("-" * 40)

