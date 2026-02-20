# main.py

from src.prediction import manual_aqi_prediction
from iot_simulation.real_time_monitor import start_live_monitoring_from_csv


def main():
    print("\n===== AeroSense AQI System =====")
    print("1️⃣ Live Monitoring (From 300 Dataset CSV - Mixed)")
    print("2️⃣ Manual AQI Calculation")
    print("3️⃣ Exit")

    choice = input("Select option (1/2/3): ").strip()

    if choice == "1":
        samples = int(input("Enter number of live samples (Example: 10 / 50 / 300): "))
        interval = float(input("Enter interval seconds (Example: 1 / 2): "))
        start_live_monitoring_from_csv(
            csv_path="data/sample_datasets/training_data.csv",
            samples=samples,
            interval=interval
        )

    elif choice == "2":
        manual_aqi_prediction()

    else:
        print("👋 Exiting AeroSense...")


if __name__ == "__main__":
    main()
