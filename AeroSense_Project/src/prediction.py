import joblib
import numpy as np

def categorize_aqi(aqi):
    if aqi <= 100:
        return "Good", "GREEN"
    elif aqi <= 200:
        return "Moderate", "YELLOW"
    else:
        return "Poor", "RED"

def predict_aqi(temperature, humidity, pressure):
    model = joblib.load("models/trained_model.pkl")
    scaler = joblib.load("models/scaler.pkl")

    input_data = np.array([[temperature, humidity, pressure]])
    input_scaled = scaler.transform(input_data)

    aqi_value = model.predict(input_scaled)[0]
    category, color = categorize_aqi(aqi_value)

    return aqi_value, category, color

