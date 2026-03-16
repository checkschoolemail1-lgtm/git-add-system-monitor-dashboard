# System Monitor Dashboard

Real-time terminal dashboard for monitoring system resources with color-coded alerts.

## 🖥️ Features

- **Live CPU Usage** - Real-time percentage with visual bar
- **Memory Monitoring** - RAM usage with detailed stats
- **Disk Usage** - Storage capacity tracking
- **Network Stats** - Data sent/received tracking
- **Top Processes** - 5 most memory-intensive processes
- **Smart Alerts** - Color-coded warnings for resource usage
- **Auto-refresh** - Updates every 2 seconds

## 🎨 Screenshot
```
============================================================
           SYSTEM MONITOR DASHBOARD
============================================================
Time: 16:35:42
CPU Cores: 4

CPU Usage:    ████████░░░░░░░░░░░░  42.3%
Memory:       ██████████████░░░░░░  68.5%
              Used: 5.2 GB / 8.0 GB
Disk:         ████████░░░░░░░░░░░░  38.2%
              Used: 45.3 GB / 120.0 GB
Network:
              Sent: 1.2 GB   (45234 packets)
              Recv: 3.4 GB   (89765 packets)

Top Processes (by memory):
------------------------------------------------------------
1. chrome                         15.2%   (PID: 1234)
2. python3                         8.5%   (PID: 5678)
3. gnome-shell                     6.3%   (PID: 9012)

Alerts:
------------------------------------------------------------
⚠️  Memory usage high: 68.5%
```

## 🚀 Installation
```bash
pip3 install psutil --break-system-packages
```

## 💻 Usage
```bash
python3 system_monitor.py
```

Press `Ctrl+C` to exit.

## 🎯 Alert Thresholds

**CPU/Memory:**
- 🔴 Critical: ≥80%
- 🟡 High: ≥60%
- 🟢 Normal: <60%

**Disk:**
- 🔴 Critical: ≥90%
- 🟡 Low: ≥80%
- 🟢 Normal: <80%

## 📋 Requirements

- Python 3.6+
- psutil library

## 🛠️ Technical Details

- Updates every 2 seconds
- Color-coded progress bars
- Sorted process list
- Human-readable sizes (KB/MB/GB)
- Cross-platform compatible

## 📚 Day 17 of 90-Day Cloud Security Engineer Journey

**Week 3 - System Monitoring**

Skills: psutil, real-time monitoring, terminal UI, resource tracking

## 📜 License

Free to use for educational purposes.
