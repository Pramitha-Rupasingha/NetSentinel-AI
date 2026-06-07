import subprocess
import socket
from datetime import datetime

def ping_host(ip):
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1", ip],
            capture_output=True, timeout=2
        )
        return result.returncode == 0
    except:
        return False

def get_hostname(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"

def discover_devices(network_prefix="192.168.1"):
    devices = []
    print(f"[*] Scanning {network_prefix}.0/24 ...")
    for i in range(1, 25):
        ip = f"{network_prefix}.{i}"
        if ping_host(ip):
            hostname = get_hostname(ip)
            devices.append({
                "ip": ip,
                "hostname": hostname,
                "status": "online",
                "discovered_at": datetime.now().isoformat()
            })
            print(f"[+] Found: {ip} - {hostname}")
    return devices

if __name__ == "__main__":
    devices = discover_devices()
    print(f"\n[*] Total devices found: {len(devices)}")
