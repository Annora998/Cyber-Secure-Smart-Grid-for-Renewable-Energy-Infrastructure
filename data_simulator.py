import pandas as pd
import numpy as np


def generate_data(n_samples=20):
    if n_samples <= 0:
        raise ValueError(f"n_samples must be positive, got {n_samples}")

    nodes = ["Grid A", "Grid B", "Grid C", "Grid D"]

    data = {
        "Node": np.random.choice(nodes, n_samples),
        "Power_Usage": np.random.normal(100, 15, n_samples),
        "Voltage": np.random.normal(220, 5, n_samples),
        "Frequency": np.random.normal(50, 0.5, n_samples),
    }

    df = pd.DataFrame(data)

    return df
