from utils.anomaly_utils import detect_anomalies_ml


def detect_anomalies(df):
    """Run ML-based anomaly detection on grid data."""
    return detect_anomalies_ml(df, model_path="model.pkl")
