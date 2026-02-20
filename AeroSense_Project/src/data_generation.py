import pandas as pd
import numpy as np
import os

def generate_sample_data(n_samples=250):
    os.makedirs("data/sample_datasets", exist_ok=True)

    np.random.seed(42)

    data = {
        "temperature": np.random.randint(20, 36, n_samples),
        "humidity": np.random.randint(30, 80, n_samples),
        "PM2.5": np.random.randint(20, 200, n_samples)
    }

    df = pd.DataFrame(data)
    df.to_csv("data/sample_datasets/training_data.csv", index=False)

    print("✅ 250-sample dataset generated at data/sample_datasets/training_data.csv")

