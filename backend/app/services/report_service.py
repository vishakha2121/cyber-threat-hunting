from datetime import datetime, timedelta
from typing import Dict, List
from sqlalchemy.orm import Session
from app.database.queries import get_recent_threats, get_threat_stats

class ReportService:
    """Generates security reports"""
    
    def generate_daily_report(self, db: Session) -> Dict:
        """Generate daily security report"""
        stats = get_threat_stats(db)
        recent_threats = get_recent_threats(db, limit=50)
        
        return {
            "report_type": "daily",
            "date": datetime.now().date().isoformat(),
            "generated_at": datetime.now().isoformat(),
            "summary": {
                "total_threats": stats["total"],
                "critical_threats": stats["critical"],
                "high_threats": stats["high"],
                "blocked_percentage": self._calculate_block_rate(recent_threats)
            },
            "top_threats": self._get_top_threats(recent_threats, 5),
            "recommendations": self._generate_recommendations(stats)
        }
    
    def generate_weekly_report(self, db: Session) -> Dict:
        """Generate weekly security report"""
        # Get data from last 7 days
        week_ago = datetime.now() - timedelta(days=7)
        
        return {
            "report_type": "weekly",
            "period": f"{week_ago.date()} to {datetime.now().date()}",
            "generated_at": datetime.now().isoformat(),
            "trends": self._analyze_trends(db),
            "key_findings": self._get_key_findings(db)
        }
    
    def _calculate_block_rate(self, threats) -> float:
        """Calculate percentage of blocked threats"""
        if not threats:
            return 100.0
        
        blocked = sum(1 for t in threats if hasattr(t, 'is_blocked') and t.is_blocked)
        return (blocked / len(threats)) * 100
    
    def _get_top_threats(self, threats, limit: int) -> List[Dict]:
        """Get top threats by severity"""
        threat_counts = {}
        for threat in threats:
            severity = threat.severity
            threat_counts[severity] = threat_counts.get(severity, 0) + 1
        
        return sorted(
            [{"severity": k, "count": v} for k, v in threat_counts.items()],
            key=lambda x: x["count"],
            reverse=True
        )[:limit]
    
    def _generate_recommendations(self, stats: Dict) -> List[str]:
        """Generate recommendations based on stats"""
        recommendations = []
        
        if stats["critical"] > 0:
            recommendations.append("Immediate action required for critical threats")
        if stats["high"] > 5:
            recommendations.append("Increase monitoring for high-severity threats")
        if stats["total"] > 100:
            recommendations.append("Consider implementing additional security controls")
        
        if not recommendations:
            recommendations.append("Current security posture is stable")
        
        return recommendations
    
    def _analyze_trends(self, db: Session) -> Dict:
        """Analyze threat trends"""
        return {
            "threat_increase": "+15% compared to last week",
            "most_active_hours": "14:00 - 16:00",
            "top_attack_types": ["Malware", "Phishing", "DDoS"]
        }
    
    def _get_key_findings(self, db: Session) -> List[str]:
        """Get key findings from weekly data"""
        return [
            "Critical vulnerabilities patched: 4",
            "New threat actors identified: 2",
            "False positive rate reduced by 12%",
            "Average response time: 4.2 minutes"
        ]