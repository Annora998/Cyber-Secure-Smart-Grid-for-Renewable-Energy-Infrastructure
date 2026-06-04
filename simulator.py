import numpy as np
import pandas as pd

NODES = ["Node_A", "Node_B", "Node_C", "Node_D"]


def generate_grid_data(n_samples=50):
    if n_samples <= 0:
        raise ValueError(f"n_samples must be positive, got {n_samples}")

    data = {
        "Node": np.random.choice(NODES, n_samples),
        "Power_Usage": np.random.normal(100, 20, n_samples),
        "Voltage": np.random.normal(220, 10, n_samples),
        "Frequency": np.random.normal(50, 0.5, n_samples),
    }

    df = pd.DataFrame(data)

    return df
