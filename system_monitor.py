#!/usr/bin/env python3
"""
System Monitor Dashboard
Real-time system resource monitoring
Day 17 - Week 3
"""

import psutil
import time
import os
from datetime import datetime

# ANSI Color codes
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BLUE = '\033[94m'
RESET = '\033[0m'


def clear_screen():
    """Clear terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')


def get_size(bytes):
    """Convert bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024.0


def create_bar(percentage, width=20):
    """Create a visual progress bar"""
    filled = int(width * percentage / 100)
    bar = '█' * filled + '░' * (width - filled)

    # Color based on percentage
    if percentage >= 80:
        color = RED
    elif percentage >= 60:
        color = YELLOW
    else:
        color = GREEN

    return f"{color}{bar}{RESET}"


def get_cpu_info():
    """Get CPU usage information"""
    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_count = psutil.cpu_count()

    return cpu_percent, cpu_count


def get_memory_info():
    """Get memory usage information"""
    mem = psutil.virtual_memory()

    return {
        'percent': mem.percent,
        'total': get_size(mem.total),
        'used': get_size(mem.used),
        'available': get_size(mem.available)
    }


def get_disk_info():
    """Get disk usage information"""
    disk = psutil.disk_usage('/')

    return {
        'percent': disk.percent,
        'total': get_size(disk.total),
        'used': get_size(disk.used),
        'free': get_size(disk.free)
    }


def get_network_info():
    """Get network usage information"""
    net_io = psutil.net_io_counters()

    return {
        'bytes_sent': get_size(net_io.bytes_sent),
        'bytes_recv': get_size(net_io.bytes_recv),
        'packets_sent': net_io.packets_sent,
        'packets_recv': net_io.packets_recv
    }


def get_top_processes(n=5):
    """Get top N processes by memory usage"""
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            processes.append({
                'name': proc.info['name'],
                'pid': proc.info['pid'],
                'memory': proc.info['memory_percent']
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    # Sort by memory usage
    processes.sort(key=lambda x: x['memory'], reverse=True)

    return processes[:n]


def check_alerts(cpu_percent, mem_percent, disk_percent):
    """Check for system alerts"""
    alerts = []

    if cpu_percent >= 80:
        alerts.append(f"{RED}CPU usage critical: {cpu_percent}%{RESET}")
    elif cpu_percent >= 60:
        alerts.append(f"{YELLOW}CPU usage high: {cpu_percent}%{RESET}")

    if mem_percent >= 80:
        alerts.append(f"{RED}Memory usage critical: {mem_percent}%{RESET}")
    elif mem_percent >= 60:
        alerts.append(f"{YELLOW} Memory usage high: {mem_percent}%{RESET}")

    if disk_percent >= 90:
        alerts.append(f"{RED}Disk space critical: {disk_percent}%{RESET}")
    elif disk_percent >= 80:
        alerts.append(f"{YELLOW}Disk space low: {disk_percent}%{RESET}")

    if not alerts:
        alerts.append(f"{GREEN}✓ All systems normal{RESET}")

    return alerts


def display_dashboard():
    """Display the system monitor dashboard"""

    # Get system info
    cpu_percent, cpu_count = get_cpu_info()
    mem_info = get_memory_info()
    disk_info = get_disk_info()
    net_info = get_network_info()
    top_procs = get_top_processes(5)
    alerts = check_alerts(
        cpu_percent, mem_info['percent'], disk_info['percent'])

    # Clear screen
    clear_screen()

    # Header
    print("=" * 60)
    print(f"{BLUE}           SYSTEM MONITOR DASHBOARD{RESET}")
    print("=" * 60)
    print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"CPU Cores: {cpu_count}")
    print()

    # CPU Usage
    print(f"{BLUE}CPU Usage:{RESET}    {create_bar(cpu_percent)} {cpu_percent:.1f}%")

    # Memory Usage
    print(
        f"{BLUE}Memory:{RESET}       {create_bar(mem_info['percent'])} {mem_info['percent']:.1f}%")
    print(f"              Used: {mem_info['used']} / {mem_info['total']}")

    # Disk Usage
    print(
        f"{BLUE}Disk:{RESET}         {create_bar(disk_info['percent'])} {disk_info['percent']:.1f}%")
    print(f"              Used: {disk_info['used']} / {disk_info['total']}")
    print()

    # Network Stats
    print(f"{BLUE}Network:{RESET}")
    print(
        f"              Sent: {net_info['bytes_sent']}   ({net_info['packets_sent']} packets)")
    print(
        f"              Recv: {net_info['bytes_recv']}   ({net_info['packets_recv']} packets)")
    print()

    # Top Processes
    print(f"{BLUE}Top Processes (by memory):{RESET}")
    print("-" * 60)
    for i, proc in enumerate(top_procs, 1):
        print(
            f"{i}. {proc['name']:<30} {proc['memory']:.1f}%   (PID: {proc['pid']})")
    print()

    # Alerts
    print(f"{BLUE}Alerts:{RESET}")
    print("-" * 60)
    for alert in alerts:
        print(alert)
    print()

    print("=" * 60)
    print(f"Press {YELLOW}Ctrl+C{RESET} to exit")


def main():
    """Main function - run continuous monitoring"""

    print(f"{GREEN}Starting System Monitor...{RESET}")
    time.sleep(1)

    try:
        while True:
            display_dashboard()
            time.sleep(2)  # Update every 2 seconds

    except KeyboardInterrupt:
        clear_screen()
        print(f"\n{GREEN}System Monitor stopped.{RESET}\n")


if __name__ == "__main__":
    main()
