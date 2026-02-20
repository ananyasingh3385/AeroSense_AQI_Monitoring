import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data_generation import generate_sample_data
from src.model_training import train_model
from src.prediction import predict_aqi
from iot_simulation.real_time_monitor import start_monitoring

def manual_prediction():
    print("\n🔢 MANUAL AQI PREDICTION\n")

    temp = float(input("Temperature (°C): "))
    hum = float(input("Humidity (%): "))
    pres = float(input("Pressure (hPa): "))

    aqi, status, color = predict_aqi(temp, hum, pres)
    symbol = "🟢" if color == "GREEN" else "🟡" if color == "YELLOW" else "🔴"

    print("\n📊 RESULT")
    print(f"{symbol} AQI: {aqi:.2f}")
    print(f"Status: {status}")

def main():
    print("🚀 AeroSense ML System Started")

    # Train once
    generate_sample_data()
    train_model()

    print("\n===== SELECT MODE =====")
    print("1️⃣ Live monitoring from 250-sample dataset")
    print("2️⃣ Manual value prediction")

    choice = input("Enter choice (1 or 2): ")

    if choice == "1":
        start_monitoring(source="dataset")
    elif choice == "2":
        manual_prediction()
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()

