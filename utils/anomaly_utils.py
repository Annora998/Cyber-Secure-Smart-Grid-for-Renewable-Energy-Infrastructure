import joblib
import numpy as np
import pandas as pd


# ── Threshold configuration ──────────────────────────────────────────────────

DEFAULT_THRESHOLDS = {
    "Power_Usage": {"low": 60, "high": 150},
    "Voltage": {"low": 180, "high": 240},
    "Frequency": {"high": 52},
}


# ── Threshold-based detection ────────────────────────────────────────────────


def detect_anomaly_simple(power, low=60, high=140):
    """Single-value threshold check on power reading.

    Returns a status string indicating whether the value is anomalous.
    """
    if power > high or power < low:
        return "⚠️ Possible Attack"
    return "Normal"


def classify_grid_issue(row, thresholds=None):
    """Classify a grid sensor row into a specific issue category.

    Parameters
    ----------
    row : pd.Series or dict
        Must contain "Power_Usage" and "Voltage"; optionally "Frequency".
    thresholds : dict | None
        Override default thresholds.

    Returns
    -------
    str
        Human-readable status label.
    """
    if thresholds is None:
        thresholds = DEFAULT_THRESHOLDS

    power = row["Power_Usage"]
    voltage = row["Voltage"]
    frequency = row.get("Frequency")

    power_thresh = thresholds.get("Power_Usage", DEFAULT_THRESHOLDS["Power_Usage"])
    voltage_thresh = thresholds.get("Voltage", DEFAULT_THRESHOLDS["Voltage"])
    freq_thresh = thresholds.get("Frequency", DEFAULT_THRESHOLDS["Frequency"])

    if power > power_thresh["high"]:
        return "🚨 Cyber Attack: Power Spike"
    if voltage > voltage_thresh["high"]:
        return "🚨 Cyber Attack: Voltage Manipulation"
    if frequency is not None and frequency > freq_thresh["high"]:
        return "🚨 Cyber Attack: Frequency Attack"
    if voltage < voltage_thresh["low"] and power < power_thresh["low"]:
        return "⚙️ Physical Grid Fault"
    return "Normal"


# ── Risk scoring ─────────────────────────────────────────────────────────────


def compute_risk_score(df, baselines=None):
    """Compute a deviation-based risk score for each row.

    Parameters
    ----------
    df : pd.DataFrame
        Must contain "Power_Usage" and "Voltage"; optionally "Frequency".
    baselines : dict | None
        Expected normal values. Defaults to {"Voltage": 220, "Frequency": 50,
        "Power_Usage": 100}.

    Returns
    -------
    pd.Series
        Risk score for each row.
    """
    if baselines is None:
        baselines = {"Voltage": 220, "Frequency": 50, "Power_Usage": 100}

    score = (
        abs(df["Voltage"] - baselines["Voltage"])
        + abs(df["Power_Usage"] - baselines["Power_Usage"])
    )
    if "Frequency" in df.columns:
        score += abs(df["Frequency"] - baselines["Frequency"])

    return score / 10


# ── ML-based detection ───────────────────────────────────────────────────────


def detect_anomalies_ml(df, model_path="model.pkl"):
    """Run the trained IsolationForest model on grid data.

    Parameters
    ----------
    df : pd.DataFrame
        Must contain "Power_Usage", "Voltage", "Frequency".
    model_path : str
        Path to the serialized model file.

    Returns
    -------
    pd.DataFrame
        Input dataframe with added "Anomaly" and "Status" columns.
    """
    model = joblib.load(model_path)
    features = df[["Power_Usage", "Voltage", "Frequency"]]
    predictions = model.predict(features)
    df["Anomaly"] = predictions
    df["Status"] = df["Anomaly"].apply(
        lambda x: "⚠️ Cyber Threat / Fault" if x == -1 else "Normal"
    )
    return df
