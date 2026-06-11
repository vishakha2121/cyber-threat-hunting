import uuid
from datetime import datetime

def generate_id(prefix: str = "") -> str:
    """Generate unique ID"""
    unique_id = str(uuid.uuid4())[:8]
    return f"{prefix}_{unique_id}" if prefix else unique_id

def format_timestamp(timestamp=None):
    """Format timestamp for display"""
    if timestamp is None:
        timestamp = datetime.now()
    return timestamp.strftime("%Y-%m-%d %H:%M:%S")

def parse_severity(score: float) -> str:
    """Convert CVSS score to severity level"""
    if score >= 9.0:
        return "critical"
    elif score >= 7.0:
        return "high"
    elif score >= 4.0:
        return "medium"
    else:
        return "low"

def calculate_risk_score(threat_count: int, severity: str) -> float:
    """Calculate risk score based on threats and severity"""
    severity_multiplier = {
        "low": 0.2,
        "medium": 0.5,
        "high": 0.8,
        "critical": 1.0
    }
    
    base_score = min(threat_count * 5, 100)
    multiplier = severity_multiplier.get(severity, 0.5)
    
    return base_score * multiplier