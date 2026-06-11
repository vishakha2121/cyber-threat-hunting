#!/usr/bin/env python3
"""
Fake Log Generator for Testing Threat Hunting Agents
Generates realistic security logs for testing
Usage: python scripts/fake_log_generator.py --count 100 --interval 1
"""

import random
import time
import sys
import argparse
import requests
from datetime import datetime
from typing import List, Dict

# Configuration
BACKEND_URL = "http://localhost:8000/api/agents/log-monitor"

# Sample log data
LOG_SOURCES = ["firewall", "ids", "webserver", "database", "application", "authentication"]
IP_ADDRESSES = [
    "192.168.1.100", "192.168.1.101", "192.168.1.102",
    "45.33.22.11", "103.45.67.89", "185.130.5.253",
    "94.23.15.66", "87.121.34.22", "196.52.43.11"
]

LOG_MESSAGES = {
    "low": [
        "Normal system operation",
        "User logged in successfully",
        "Configuration file accessed",
        "Regular backup completed",
        "System health check passed"
    ],
    "medium": [
        "Failed login attempt",
        "Suspicious file access detected",
        "Unusual outbound connection",
        "Permission denied error",
        "Rate limit exceeded"
    ],
    "high": [
        "Multiple failed authentication attempts",
        "SQL injection attempt detected",
        "Suspicious process execution",
        "Unauthorized access attempt",
        "Data exfiltration suspected"
    ],
    "critical": [
        "🚨 CRITICAL: Ransomware detected",
        "🚨 CRITICAL: Data breach in progress",
        "🚨 CRITICAL: Zero-day exploit detected",
        "🚨 CRITICAL: Privilege escalation attempt",
        "🚨 CRITICAL: Malware outbreak detected"
    ]
}

def generate_log() -> Dict:
    """Generate a single fake log entry"""
    severity = random.choices(
        ['low', 'medium', 'high', 'critical'],
        weights=[40, 35, 20, 5]
    )[0]
    
    return {
        "timestamp": datetime.now().isoformat(),
        "source": random.choice(LOG_SOURCES),
        "message": random.choice(LOG_MESSAGES[severity]),
        "severity": severity,
        "is_blocked": severity in ['high', 'critical'] and random.choice([True, False]),
        "ip_address": random.choice(IP_ADDRESSES),
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

def send_to_backend(log: Dict):
    """Send log to backend API"""
    try:
        # In production, this would POST to your API
        # response = requests.post(BACKEND_URL, json=log)
        # return response.status_code == 200
        
        # For demo, just print
        print(f"[{log['timestamp']}] [{log['source']}] [{log['severity'].upper()}] {log['message']} - {log['ip_address']}")
        return True
    except Exception as e:
        print(f"Error sending log: {e}")
        return False

def generate_logs(count: int, interval: float = 0, output_file: str = None):
    """Generate multiple logs"""
    logs_generated = 0
    logs = []
    
    print(f"Generating {count} fake logs...")
    print("=" * 60)
    
    for i in range(count):
        log = generate_log()
        logs.append(log)
        
        # Print to console
        severity_color = {
            'low': '📘',
            'medium': '📙', 
            'high': '🟠',
            'critical': '🔴'
        }
        print(f"{severity_color[log['severity']]} Log {i+1}/{count}: {log['message']}")
        
        # Send to backend (optional)
        # send_to_backend(log)
        
        logs_generated += 1
        
        if interval > 0 and i < count - 1:
            time.sleep(interval)
    
    # Save to file if specified
    if output_file:
        import json
        with open(output_file, 'w') as f:
            json.dump(logs, f, indent=2)
        print(f"\n✅ Logs saved to {output_file}")
    
    print("\n" + "=" * 60)
    print(f"✅ Generated {logs_generated} logs successfully!")
    
    # Print statistics
    severity_counts = {}
    for log in logs:
        severity_counts[log['severity']] = severity_counts.get(log['severity'], 0) + 1
    
    print("\n📊 Statistics:")
    for severity, count in severity_counts.items():
        print(f"   {severity.upper()}: {count} ({count/len(logs)*100:.1f}%)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate fake security logs for testing')
    parser.add_argument('--count', type=int, default=50, help='Number of logs to generate')
    parser.add_argument('--interval', type=float, default=0, help='Interval between logs (seconds)')
    parser.add_argument('--output', type=str, help='Output file to save logs (JSON format)')
    parser.add_argument('--send', action='store_true', help='Send logs to backend API')
    
    args = parser.parse_args()
    
    generate_logs(args.count, args.interval, args.output)