<div align="center">

<img src="https://img.shields.io/badge/NetSentinel-AI-00d4aa?style=for-the-badge&logo=shield&logoColor=white" alt="NetSentinel AI"/>

# 🛡️ NetSentinel AI

### AI-powered Enterprise Network Security Monitoring Platform

*Detect threats. Score risks. Protect networks — in real time.*

<br/>

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.9-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Scapy](https://img.shields.io/badge/Scapy-2.7-1a1a2e?style=flat-square&logo=python&logoColor=white)](https://scapy.net)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)]()

<br/>

</div>

---

## 📌 What is NetSentinel AI?

**NetSentinel AI** is a real-time network security monitoring platform built for **SOC (Security Operations Center)** environments. It combines **rule-based threat detection** with **machine learning anomaly detection** to identify attacks that traditional systems miss.

> Built as a flagship cybersecurity project demonstrating skills in **network security**, **threat detection**, **incident response**, **AI/ML**, and **DevSecOps**.

---

## ⚡ Key Capabilities
🔍 Live Device Discovery     →  Auto-scans network, flags rogue/unknown devices
🚨 Port Scan Detection       →  Detects nmap-style attacks in real time
🔐 Brute Force Detection     →  Catches SSH/RDP credential stuffing attacks
🤖 AI Anomaly Detection      →  Isolation Forest ML — catches 3AM logins, traffic spikes
📊 Risk Scoring Engine       →  0–100 risk score per device with reason breakdown
🌐 Threat Intelligence       →  VirusTotal + AbuseIPDB malicious IP lookup
⚡ REST API                  →  FastAPI-powered endpoints for all modules
📈 Security Dashboard        →  React frontend with live threat feed

---

## 🏗️ System Architecture
┌─────────────────────────────────────────────────────────┐
│                    NETWORK TRAFFIC                       │
└──────────────────────────┬──────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────┐
│              PACKET CAPTURE ENGINE                       │
│                    (Scapy)                               │
│         src_ip │ dst_ip │ protocol │ port               │
└──────────────────────────┬──────────────────────────────┘
│
┌────────────┼────────────┐
▼            ▼            ▼
┌──────────────┐ ┌──────────┐ ┌────────────────┐
│  Port Scan   │ │  Brute   │ │   Bandwidth    │
│  Detector    │ │  Force   │ │   Monitor      │
│  (50+ ports/ │ │ Detector │ │  (spike alert) │
│   4 seconds) │ │(5 fails/ │ │                │
└──────┬───────┘ │  60sec)  │ └───────┬────────┘
│         └────┬─────┘         │
└──────────────┼───────────────┘
▼
┌─────────────────────────────────────────────────────────┐
│            AI ANOMALY DETECTION ENGINE                   │
│              (Isolation Forest — sklearn)                │
│     Analyzes: login_hour │ packet_count │ connections   │
│     Output: anomaly_score │ risk_level                  │
└──────────────────────────┬──────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────┐
│              RISK SCORING ENGINE                         │
│                   Score: 0 – 100                         │
│   LOW (0-20) │ MEDIUM (21-40) │ HIGH (41-70) │ CRITICAL  │
└──────────────────────────┬──────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────┐
│           FASTAPI REST API  (port 8000)                  │
│    /devices │ /detect/* │ /risk/score │ /alerts          │
└──────────────────────────┬──────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────┐
│              REACT SECURITY DASHBOARD                    │
│   Live Threat Feed │ Device Table │ Risk Charts          │
└─────────────────────────────────────────────────────────┘

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | Python 3.14, FastAPI, Uvicorn | REST API + server |
| **AI/ML** | Scikit-learn, Isolation Forest, NumPy | Anomaly detection |
| **Networking** | Scapy, Socket, Psutil | Packet capture + device discovery |
| **Threat Intel** | VirusTotal API, AbuseIPDB API | Malicious IP lookup |
| **Frontend** | React, Chart.js | Security dashboard |
| **DevOps** | Docker, Docker Compose, GitHub Actions | Containerization + CI/CD |
| **Database** | SQLite (v1) → PostgreSQL (v2) | Alert + device storage |
| **Platform** | Linux/WSL2, AWS EC2 | Deployment |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Linux or WSL2 (required for packet capture)
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/Pramitha-Rupasingha/NetSentinel-AI.git
cd NetSentinel-AI

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the API server
uvicorn backend.main:app --reload --port 8000
```

### Access API Docs
http://localhost:8000/docs

---

## 📡 API Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| `GET` | `/api/v1/devices` | Discover all network devices | — |
| `POST` | `/api/v1/detect/port-scan` | Detect port scan activity | — |
| `POST` | `/api/v1/detect/brute-force` | Detect brute force attempts | — |
| `POST` | `/api/v1/detect/anomaly` | AI-powered anomaly check | — |
| `POST` | `/api/v1/risk/score` | Calculate device risk score | — |
| `GET` | `/api/v1/alerts/summary` | Get alerts dashboard summary | — |
| `GET` | `/health` | API health check | — |

---

## 🧪 Testing Modules

```bash
# Device Discovery — scans live network
python3 backend/discovery/device_discovery.py

# Port Scan Detection — simulates nmap attack
python3 backend/detection/port_scan_detector.py

# Brute Force Detection — simulates SSH attack
python3 backend/detection/brute_force_detector.py

# AI Anomaly Detection — tests ML model
python3 backend/detection/anomaly_detector.py

# Risk Scoring Engine — scores test devices
python3 backend/scoring/risk_engine.py
```

---

## 📁 Project Structure
NetSentinel-AI/
│
├── backend/
│   ├── api/
│   │   ├── init.py
│   │   └── routes.py          # All FastAPI endpoints
│   ├── capture/
│   │   └── init.py        # Packet capture (Scapy)
│   ├── detection/
│   │   ├── anomaly_detector.py    # Isolation Forest ML
│   │   ├── brute_force_detector.py
│   │   └── port_scan_detector.py
│   ├── discovery/
│   │   └── device_discovery.py    # Network device scanner
│   ├── scoring/
│   │   └── risk_engine.py         # 0-100 risk scoring
│   ├── threat_intel/
│   │   └── init.py        # VirusTotal / AbuseIPDB
│   └── main.py                # FastAPI app entry point
│
├── frontend/                  # React dashboard
├── tests/                     # Unit tests
├── requirements.txt
├── .gitignore
└── README.md

---

## 🔍 Detection Logic

### Port Scan Detection
IF single_ip scans 10+ unique ports WITHIN 5 seconds
→ ALERT: Port Scan Detected | Severity: HIGH

### Brute Force Detection
IF single_ip has 5+ failed logins WITHIN 60 seconds
→ ALERT: Brute Force Attack | Severity: HIGH

### AI Anomaly Detection
Training data: normal office hours traffic patterns
IF behavior deviates significantly (3AM login, traffic spike)
→ Isolation Forest flags as ANOMALY
→ Risk score calculated

### Risk Scoring
Port Scan Detected    → +40 points
Brute Force Detected  → +35 points
Rogue/Unknown Device  → +25 points
Malicious IP          → +30 points
Bandwidth Anomaly     → +20 points
Unusual Login Time    → +15 points
─────────────────────────────────
Max Score: 100 | CRITICAL: 70+

---

## 🔮 Roadmap

- [x] Device Discovery Engine
- [x] Port Scan Detection
- [x] Brute Force Detection
- [x] AI Anomaly Detection (Isolation Forest)
- [x] Risk Scoring Engine (0-100)
- [x] FastAPI REST API
- [ ] React Security Dashboard
- [ ] Docker + Docker Compose
- [ ] AWS EC2 Deployment
- [ ] VirusTotal / AbuseIPDB Integration
- [ ] Email Alert System
- [ ] GitHub Actions CI/CD

---

## 🎯 Skills Demonstrated

`Network Security` `Threat Detection` `Incident Response` `SOC Concepts`
`Python` `FastAPI` `Machine Learning` `Anomaly Detection` `Scapy`
`REST API Design` `Docker` `DevSecOps` `Linux` `AWS`

---

## ⚠️ Disclaimer

> This tool is developed for **authorized network monitoring and educational purposes only**.
> Always obtain explicit permission before scanning any network infrastructure.
> Unauthorized network scanning is illegal under computer crime laws.

---

## 👨‍💻 Author

**Pramitha Rupasingha**
Cyber Security Undergraduate — SLIIT (Sri Lanka Institute of Information Technology)

[![GitHub](https://img.shields.io/badge/GitHub-Pramitha--Rupasingha-181717?style=flat-square&logo=github)](https://github.com/Pramitha-Rupasingha)

---

<div align="center">

*Built with ❤️ for network defenders everywhere*

</div>
