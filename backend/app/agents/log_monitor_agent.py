import random
from datetime import datetime
from sqlalchemy.orm import Session
from app.agents.base_agent import BaseAgent
from app.database.queries import save_threat_log

class LogMonitorAgent(BaseAgent):
    """Monitors system logs for security threats"""
    
    def __init__(self):
        super().__init__("Log Monitor Agent")
        
    def generate_mock_logs(self):
        """Generate realistic mock log entries for practice"""
        log_sources = ["firewall", "ids", "webserver", "database", "application"]
        log_messages = [
            "Failed login attempt from IP",
            "Suspicious outbound connection detected",
            "Multiple authentication failures",
            "SQL injection attempt detected",
            "XSS attack pattern identified",
            "Malware signature matched",
            "Unusual process execution",
            "Privilege escalation attempt",
            "Port scanning detected",
            "Brute force attack in progress"
        ]
        severities = ["low", "medium", "high", "critical"]
        
        # Generate 1-5 random logs per scan
        logs = []
        for _ in range(random.randint(1, 5)):
            log = {
                "source": random.choice(log_sources),
                "message": f"{random.choice(log_messages)} {random.randint(1000, 9999)}",
                "severity": random.choice(severities),
                "ip_address": f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,255)}",
                "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                "is_blocked": random.choice([True, False])
            }
            logs.append(log)
        
        return logs
    
    def scan(self, db: Session) -> dict:
        """Scan logs and identify threats"""
        mock_logs = self.generate_mock_logs()
        threats_found = 0
        
        for log in mock_logs:
            # Determine if this is a real threat
            is_threat = log["severity"] in ["high", "critical"]
            
            if is_threat:
                threats_found += 1
                log["message"] = f"🚨 ALERT: {log['message']}"
            
            # Save to database
            save_threat_log(db, log)
        
        return {
            "agent": self.name,
            "logs_processed": len(mock_logs),
            "threats_found": threats_found,
            "timestamp": datetime.now().isoformat()
        }