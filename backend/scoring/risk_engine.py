from datetime import datetime

def calculate_risk_score(device_data: dict) -> dict:
    score = 0
    reasons = []

    if device_data.get("port_scan_detected"):
        score += 40
        reasons.append("Port scan activity detected")

    if device_data.get("brute_force_detected"):
        score += 35
        reasons.append("Brute force attack detected")

    if device_data.get("is_unknown"):
        score += 25
        reasons.append("Unknown/rogue device")

    if device_data.get("malicious_ip"):
        score += 30
        reasons.append("Known malicious IP")

    if device_data.get("bandwidth_anomaly"):
        score += 20
        reasons.append("Bandwidth spike detected")

    if device_data.get("unusual_login_time"):
        score += 15
        reasons.append("Unusual login time")

    score = min(score, 100)

    if score >= 70:
        severity = "CRITICAL"
    elif score >= 40:
        severity = "HIGH"
    elif score >= 20:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    return {
        "ip": device_data.get("ip", "Unknown"),
        "risk_score": score,
        "severity": severity,
        "reasons": reasons,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    test_devices = [
        {
            "ip": "192.168.1.25",
            "port_scan_detected": True,
            "brute_force_detected": True,
            "is_unknown": False,
            "malicious_ip": False,
            "bandwidth_anomaly": False,
            "unusual_login_time": False
        },
        {
            "ip": "192.168.1.50",
            "port_scan_detected": False,
            "brute_force_detected": False,
            "is_unknown": True,
            "malicious_ip": True,
            "bandwidth_anomaly": False,
            "unusual_login_time": False
        },
        {
            "ip": "192.168.1.5",
            "port_scan_detected": False,
            "brute_force_detected": False,
            "is_unknown": False,
            "malicious_ip": False,
            "bandwidth_anomaly": False,
            "unusual_login_time": False
        }
    ]

    print("[*] Risk Scoring Engine Results:")
    print("-" * 45)
    for device in test_devices:
        result = calculate_risk_score(device)
        print(f"\n IP       : {result['ip']}")
        print(f" Score    : {result['risk_score']}/100")
        print(f" Severity : {result['severity']}")
        print(f" Reasons  : {', '.join(result['reasons']) if result['reasons'] else 'None'}")
