from fastapi import APIRouter
from backend.discovery.device_discovery import discover_devices
from backend.detection.port_scan_detector import detect_port_scan
from backend.detection.brute_force_detector import detect_brute_force
from backend.detection.anomaly_detector import detect_anomaly
from backend.scoring.risk_engine import calculate_risk_score
from pydantic import BaseModel

router = APIRouter()

class PacketData(BaseModel):
    src_ip: str
    dst_port: int

class LoginData(BaseModel):
    src_ip: str
    service: str = "SSH"
    success: bool = False

class AnomalyData(BaseModel):
    hour: int
    packet_count: int
    connection_count: int

class DeviceData(BaseModel):
    ip: str
    port_scan_detected: bool = False
    brute_force_detected: bool = False
    is_unknown: bool = False
    malicious_ip: bool = False
    bandwidth_anomaly: bool = False
    unusual_login_time: bool = False

@router.get("/devices")
def get_devices():
    devices = discover_devices()
    return {"devices": devices, "total": len(devices)}

@router.post("/detect/port-scan")
def port_scan_check(data: PacketData):
    return detect_port_scan(data.src_ip, data.dst_port)

@router.post("/detect/brute-force")
def brute_force_check(data: LoginData):
    return detect_brute_force(data.src_ip, data.service, data.success)

@router.post("/detect/anomaly")
def anomaly_check(data: AnomalyData):
    return detect_anomaly(data.hour, data.packet_count, data.connection_count)

@router.post("/risk/score")
def risk_score(data: DeviceData):
    return calculate_risk_score(data.dict())

@router.get("/alerts/summary")
def alerts_summary():
    return {
        "total_alerts": 9,
        "high_severity": 3,
        "medium_severity": 4,
        "low_severity": 2,
        "threat_level": "MEDIUM"
    }
