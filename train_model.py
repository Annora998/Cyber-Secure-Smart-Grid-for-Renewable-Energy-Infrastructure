import logging
import sys

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MODEL_PATH = "model.pkl"


def train_and_save_model(output_path=MODEL_PATH):
    logger.info("Generating training data...")
    data = pd.DataFrame({
        "Power_Usage": np.random.normal(100, 20, 500),
        "Voltage": np.random.normal(220, 10, 500),
        "Frequency": np.random.normal(50, 0.5, 500),
    })

    logger.info("Training IsolationForest model...")
    try:
        model = IsolationForest(contamination=0.05)
        model.fit(data)
    except Exception as exc:
        logger.error("Model training failed: %s", exc)
        raise RuntimeError(f"Model training failed: {exc}") from exc

    try:
        joblib.dump(model, output_path)
    except OSError as exc:
        logger.error("Failed to save model to '%s': %s", output_path, exc)
        raise OSError(
            f"Failed to save model to '{output_path}': {exc}"
        ) from exc

    logger.info("Model trained and saved to '%s'", output_path)


if __name__ == "__main__":
    try:
        train_and_save_model()
    except Exception as exc:
        logger.error("Fatal error: %s", exc)
        sys.exit(1)
