# 06-ai-predictive-maintenance/ai-predictive-maintenance-detector.py

"""
AI-Driven Predictive Maintenance (PdM) Anomaly Detector
Monitors Vibration (mm/s), Bearing Temperature (°C), and Motor Current (A)
for critical solar cell manufacturing assets (PECVD Vacuum Pumps & Drive Motors).
"""

import random
import math

try:
    import numpy as np
    from sklearn.ensemble import IsolationForest
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False


def generate_sensor_telemetry(num_normal=120):
    """
    Simulates baseline healthy sensor readings and test readings
    from a PECVD Dry Vacuum Pump / Conveyor Drive Motor.
    Features: [Vibration_mm_s, Temperature_C, Current_Amps]
    """
    random.seed(42)
    healthy_data = []

    for _ in range(num_normal):
        vib = round(random.gauss(2.1, 0.25), 2)     # Normal ISO 10816: ~1.5 - 2.8 mm/s
        temp = round(random.gauss(54.0, 2.5), 1)    # Normal bearing temp: ~50 - 60 °C
        curr = round(random.gauss(14.2, 0.4), 2)    # Normal motor current: ~13.5 - 15.0 A
        healthy_data.append([vib, temp, curr])

    # Simulated live readings to evaluate (Normal + Early Faults)
    live_readings = [
        {"machine": "PECVD-Pump-01", "values": [2.15, 55.2, 14.1], "note": "Normal operation"},
        {"machine": "ScreenPrint-Motor-02", "values": [2.30, 56.8, 14.4], "note": "Normal load"},
        {"machine": "PECVD-Pump-02", "values": [5.85, 78.4, 17.9], "note": "High vibration & heat (Bearing spalling)"},
        {"machine": "Firing-Blower-01", "values": [4.90, 72.1, 16.5], "note": "Fan imbalance / belt misalignment"},
        {"machine": "Wafer-Conveyor-03", "values": [2.05, 53.0, 14.0], "note": "Normal operation"},
    ]
    return healthy_data, live_readings


def diagnose_fault(vib, temp, curr):
    """Provides actionable mechanical maintenance recommendations."""
    actions = []
    if vib > 4.5:
        actions.append("Inspect bearing housing, check shaft alignment, and verify rotor balance.")
    if temp > 70.0:
        actions.append("Check bearing lubrication level, cooling fan airflow, and thermal overload.")
    if curr > 16.0:
        actions.append("Inspect for mechanical binding, seized rollers, or vacuum pump exhaust restriction.")
    return " ".join(actions) if actions else "Continue routine Preventive Maintenance (PM) monitoring."


def run_predictive_maintenance():
    print("=================================================================")
    print("  SOLAR CELL LINE - AI PREDICTIVE MAINTENANCE (PdM) MONITOR")
    print("=================================================================\n")

    healthy_data, live_readings = generate_sensor_telemetry()

    if HAS_SKLEARN:
        print("[Engine] Running Scikit-Learn Isolation Forest Anomaly Model...\n")
        X_train = np.array(healthy_data)
        model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
        model.fit(X_train)
    else:
        print("[Engine] Running Statistical Z-Score Baseline Model (Install scikit-learn for ML mode)...\n")
        means = [sum(col) / len(col) for col in zip(*healthy_data)]
        stds = [
            math.sqrt(sum((x - m) ** 2 for x in col) / len(col))
            for col, m in zip(zip(*healthy_data), means)
        ]

    for item in live_readings:
        machine = item["machine"]
        vib, temp, curr = item["values"]

        if HAS_SKLEARN:
            prediction = model.predict(np.array([[vib, temp, curr]]))[0]
            is_anomaly = prediction == -1
        else:
            z_scores = [abs((val - m) / s) for val, m, s in zip([vib, temp, curr], means, stds)]
            is_anomaly = max(z_scores) > 3.0

        status = "ALERT: EARLY FAULT PREDICTED" if is_anomaly else "HEALTHY"
        print(f"Asset   : {machine}")
        print(f"Sensors : Vibration = {vib} mm/s | Temp = {temp} °C | Current = {curr} A")
        print(f"Status  : {status}")

        if is_anomaly:
            recommendation = diagnose_fault(vib, temp, curr)
            print(f"Action  : {recommendation}")
        print("-" * 65)


if __name__ == "__main__":
    run_predictive_maintenance()
  
