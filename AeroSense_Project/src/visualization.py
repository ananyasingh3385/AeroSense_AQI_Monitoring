import pandas as pd
import matplotlib.pyplot as plt

def plot_aqi():
    df = pd.read_csv("data/raw/sensor_data.csv")

    aqi = df["AQI"]

    plt.figure(figsize=(10, 5))
    plt.plot(aqi, label="AQI Value", linewidth=2)

    # AQI zones
    plt.axhspan(0, 100, color="green", alpha=0.2, label="Good")
    plt.axhspan(100, 200, color="yellow", alpha=0.2, label="Moderate")
    plt.axhspan(200, max(aqi)+20, color="red", alpha=0.2, label="Poor")

    plt.xlabel("Sample Index")
    plt.ylabel("AQI")
    plt.title("AeroSense AQI Visualization")
    plt.legend()
    plt.grid(True)

    plt.show()

