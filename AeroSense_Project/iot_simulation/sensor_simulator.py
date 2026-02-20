import pandas as pd
import time

def stream_from_dataset(interval=2):
    """
    Stream sensor data row-by-row from 250-sample dataset
    to simulate real-time IoT monitoring
    """
    df = pd.read_csv("data/sample_datasets/training_data.csv")

    for _, row in df.iterrows():
        yield (
            row["temperature"],
            row["humidity"],
            row["PM2.5"]
        )
        time.sleep(interval)

