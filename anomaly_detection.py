from utils.anomaly_utils import detect_anomaly_simple


def detect_anomaly(power):
    """Threshold-based anomaly check on a single power reading."""
    return detect_anomaly_simple(power, low=60, high=140)
