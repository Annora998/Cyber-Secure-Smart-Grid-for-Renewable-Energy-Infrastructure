def detect_anomaly(power):
    if not isinstance(power, (int, float)):
        raise TypeError(f"power must be numeric, got {type(power).__name__}")

    if power > 140 or power < 60:
        return "⚠️ Possible Attack"

    return "Normal"
