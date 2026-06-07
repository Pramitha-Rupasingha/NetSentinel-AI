from collections import defaultdict
from datetime import datetime

failed_logins = defaultdict(list)

FAIL_THRESHOLD = 5
TIME_WINDOW = 60

def detect_brute_force(src_ip, service="SSH", success=False, timestamp=None):
    if timestamp is None:
        timestamp = datetime.now().timestamp()

    if success:
        failed_logins[src_ip] = []
        return {"alert": False, "message": "Login successful, counter reset"}

    failed_logins[src_ip].append(timestamp)

    recent = [
        t for t in failed_logins[src_ip]
        if timestamp - t <= TIME_WINDOW
    ]
    failed_logins[src_ip] = recent

    if len(recent) >= FAIL_THRESHOLD:
        return {
            "alert": True,
            "severity": "HIGH",
            "type": "Brute Force Attack Detected",
            "src_ip": src_ip,
            "service": service,
            "failed_attempts": len(recent),
            "time_window": TIME_WINDOW,
            "timestamp": datetime.now().isoformat()
        }
    return {
        "alert": False,
        "src_ip": src_ip,
        "failed_attempts": len(recent)
    }

if __name__ == "__main__":
    print("[*] Simulating SSH brute force from 192.168.1.87...")
    for i in range(1, 10):
        result = detect_brute_force("192.168.1.87", service="SSH")
        if result["alert"]:
            print(f"\n🚨 ALERT: {result['type']}")
            print(f"   Source IP : {result['src_ip']}")
            print(f"   Service   : {result['service']}")
            print(f"   Attempts  : {result['failed_attempts']}")
            print(f"   Severity  : {result['severity']}")
            break
