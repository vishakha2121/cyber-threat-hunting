from datetime import datetime
from typing import List, Dict

class AlertService:
    """Manages security alerts and notifications"""
    
    def __init__(self):
        self.alerts = []
        
    def create_alert(self, title: str, description: str, severity: str, source: str) -> Dict:
        """Create a new security alert"""
        alert = {
            "id": len(self.alerts) + 1,
            "title": title,
            "description": description,
            "severity": severity,  # info, warning, error, critical
            "source": source,
            "timestamp": datetime.now().isoformat(),
            "status": "active"
        }
        self.alerts.append(alert)
        return alert
    
    def get_active_alerts(self) -> List[Dict]:
        """Get all active alerts"""
        return [a for a in self.alerts if a["status"] == "active"]
    
    def acknowledge_alert(self, alert_id: int) -> Dict:
        """Acknowledge and resolve an alert"""
        for alert in self.alerts:
            if alert["id"] == alert_id:
                alert["status"] = "resolved"
                alert["resolved_at"] = datetime.now().isoformat()
                return alert
        return None
    
    def get_alert_summary(self) -> Dict:
        """Get alert statistics"""
        active = len(self.get_active_alerts())
        total = len(self.alerts)
        
        return {
            "total_alerts": total,
            "active_alerts": active,
            "resolved_alerts": total - active,
            "alerts_by_severity": self._group_by_severity()
        }
    
    def _group_by_severity(self) -> Dict:
        """Group alerts by severity"""
        severity_counts = {"critical": 0, "error": 0, "warning": 0, "info": 0}
        for alert in self.alerts:
            if alert["severity"] in severity_counts:
                severity_counts[alert["severity"]] += 1
        return severity_counts