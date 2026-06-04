import logging

import joblib

logger = logging.getLogger(__name__)

_model = None

REQUIRED_COLUMNS = ["Power_Usage", "Voltage", "Frequency"]


def _load_model(path="model.pkl"):
    global _model
    try:
        _model = joblib.load(path)
    except FileNotFoundError:
        logger.error("Model file '%s' not found. Run train_model.py first.", path)
        raise FileNotFoundError(
            f"Model file '{path}' not found. Run train_model.py first."
        )
    except Exception as exc:
        logger.error("Failed to load model from '%s': %s", path, exc)
        raise RuntimeError(f"Failed to load model from '{path}': {exc}") from exc
    return _model


def _get_model():
    if _model is None:
        _load_model()
    return _model


def detect_anomalies(df):
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(
            f"Input DataFrame is missing required columns: {missing}"
        )

    if df.empty:
        logger.warning("detect_anomalies called with an empty DataFrame")
        df["Anomaly"] = []
        df["Status"] = []
        return df

    model = _get_model()

    features = df[REQUIRED_COLUMNS]

    try:
        predictions = model.predict(features)
    except Exception as exc:
        logger.error("Model prediction failed: %s", exc)
        raise RuntimeError(f"Model prediction failed: {exc}") from exc

    df["Anomaly"] = predictions
    df["Status"] = df["Anomaly"].apply(
        lambda x: "⚠️ Cyber Threat / Fault" if x == -1 else "Normal"
    )

    return df
