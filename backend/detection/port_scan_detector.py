from collections import defaultdict
from datetime import datetime

port_scan_tracker = defaultdict(list)

SCAN_THRESHOLD = 10
TIME_WINDOW = 5

def detect_port_scan(src_ip, dst_port, timestamp=None):
    if timestamp is None:
        timestamp = datetime.now().timestamp()
    
    port_scan_tracker[src_ip].append({
        "port": dst_port,
        "time": timestamp
    })
    
    recent = [
        p for p in port_scan_tracker[src_ip]
        if timestamp - p["time"] <= TIME_WINDOW
    ]
    port_scan_tracker[src_ip] = recent
    unique_ports = set(p["port"] for p in recent)
    
    if len(unique_ports) >= SCAN_THRESHOLD:
        return {
            "alert": True,
            "severity": "HIGH",
            "type": "Port Scan Detected",
            "src_ip": src_ip,
            "ports_scanned": len(unique_ports),
            "time_window": TIME_WINDOW,
            "timestamp": datetime.now().isoformat()
        }
    return {"alert": False, "src_ip": src_ip, "ports_scanned": len(unique_ports)}

if __name__ == "__main__":
    print("[*] Simulating port scan from 192.168.1.25...")
    for port in range(1, 20):
        result = detect_port_scan("192.168.1.25", port)
        if result["alert"]:
            print(f"\n🚨 ALERT: {result['type']}")
            print(f"   Source IP : {result['src_ip']}")
            print(f"   Ports     : {result['ports_scanned']}")
            print(f"   Severity  : {result['severity']}")
            break
