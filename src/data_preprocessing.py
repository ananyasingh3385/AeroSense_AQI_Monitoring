# src/data_preprocessing.py

import os
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
import joblib

class AirQualityPreprocessor:
    def __init__(self):
        self.label_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        self.feature_columns = ['temperature', 'humidity', 'PM2.5']

    def process_pipeline(self, data_path, fit=True):
        """
        Load CSV safely regardless of where script is run from
        """

        # 🔥 ALWAYS resolve path relative to PROJECT ROOT
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        CSV_PATH = os.path.join(BASE_DIR, data_path)

        print(f"\n[DEBUG] Reading CSV from:\n{CSV_PATH}")

        if not os.path.exists(CSV_PATH):
            raise FileNotFoundError(f"Dataset not found at: {CSV_PATH}")

        df = pd.read_csv(CSV_PATH)

        if df.empty:
            raise ValueError("CSV file is empty")

        # ---- Features ----
        X = df[self.feature_columns]

        # ---- AQI LABEL CREATION ----
        aqi = (X['PM2.5'] * 0.6) + (X['temperature'] * 0.2) + (X['humidity'] * 0.2)

        labels = pd.cut(
            aqi,
            bins=[0, 50, 100, 500],
            labels=['Good', 'Moderate', 'Poor']
        )

        if fit:
            y = self.label_encoder.fit_transform(labels)
            X_scaled = self.scaler.fit_transform(X)
        else:
            y = self.label_encoder.transform(labels)
            X_scaled = self.scaler.transform(X)

        return X_scaled, y, df

    def save_preprocessor(self):
        os.makedirs("models", exist_ok=True)
        joblib.dump(self.scaler, "models/scaler.pkl")
        joblib.dump(self.label_encoder, "models/label_encoder.pkl")
        print("✓ Preprocessor saved")

    def load_preprocessor(self):
        self.scaler = joblib.load("models/scaler.pkl")
        self.label_encoder = joblib.load("models/label_encoder.pkl")
        print("✓ Preprocessor loaded")
