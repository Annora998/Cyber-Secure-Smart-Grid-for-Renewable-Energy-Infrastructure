import hashlib
import logging
import os

import joblib

logger = logging.getLogger(__name__)

MODEL_PATH = "model.pkl"


def _verify_model_integrity(path):
    """Verify model file integrity using a known SHA-256 hash."""
    expected_hash = os.environ.get("MODEL_PKL_SHA256")
    if not expected_hash:
        logger.warning(
            "MODEL_PKL_SHA256 env var not set — skipping model integrity check. "
            "Set this variable to the SHA-256 hash of model.pkl for production use."
        )
        return

    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    actual_hash = sha256.hexdigest()

    if actual_hash != expected_hash:
        raise RuntimeError(
            f"Model integrity check failed for {path}. "
            f"Expected hash {expected_hash}, got {actual_hash}. "
            "The model file may have been tampered with."
        )


_verify_model_integrity(MODEL_PATH)
model = joblib.load(MODEL_PATH)


def detect_anomalies(df):

    features = df[["Power_Usage", "Voltage", "Frequency"]]

    predictions = model.predict(features)

    df["Anomaly"] = predictions

    df["Status"] = df["Anomaly"].apply(
        lambda x: "⚠️ Cyber Threat / Fault" if x == -1 else "Normal"
    )

    return df