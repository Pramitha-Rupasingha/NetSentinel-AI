import numpy as np
from sklearn.ensemble import IsolationForest
from datetime import datetime

model = IsolationForest(contamination=0.1, random_state=42)

training_data = np.array([
    [8, 500, 10],   [9, 600, 12],
    [10, 550, 11],  [11, 700, 15],
    [12, 800, 20],  [13, 750, 18],
    [14, 600, 14],  [15, 500, 10],
    [16, 550, 12],  [17, 480, 9],
])

model.fit(training_data)

def detect_anomaly(hour: int, packet_count: int, connection_count: int):
    features = np.array([[hour, packet_count, connection_count]])
    prediction = model.predict(features)
    score = model.decision_function(features)[0]
    risk_score = int((1 - (score + 0.5)) * 100)
    risk_score = max(0, min(100, risk_score))
    is_anomaly = prediction[0] == -1

    return {
        "is_anomaly": is_anomaly,
        "risk_score": risk_score,
        "hour": hour,
        "packet_count": packet_count,
        "connection_count": connection_count,
        "severity": "HIGH" if risk_score > 70 else "MEDIUM" if risk_score > 40 else "LOW",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    print("[*] AI Anomaly Detection Results:")
    print("-" * 45)

    test_cases = [
        (10, 600, 12, "Normal office hours traffic"),
        (3, 5000, 80, "3AM massive traffic spike"),
        (14, 550, 11, "Normal afternoon traffic"),
        (2, 100, 50, "2AM unusual connections"),
    ]

    for hour, packets, conns, description in test_cases:
        result = detect_anomaly(hour, packets, conns)
        status = "🚨 ANOMALY" if result["is_anomaly"] else "✅ NORMAL"
        print(f"\n {status} — {description}")
        print(f" Hour: {hour}:00 | Packets: {packets} | Connections: {conns}")
        print(f" Risk Score : {result['risk_score']}/100 | Severity: {result['severity']}")
