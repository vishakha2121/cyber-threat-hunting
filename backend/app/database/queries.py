from sqlalchemy.orm import Session
from app.database.models import ThreatLog, Vulnerability, Recommendation, AgentStatus
from datetime import datetime, timedelta

# Threat Log Queries
def save_threat_log(db: Session, log_data: dict):
    """Save a threat log to database"""
    threat_log = ThreatLog(**log_data)
    db.add(threat_log)
    db.commit()
    db.refresh(threat_log)
    return threat_log

def get_recent_threats(db: Session, limit: int = 100):
    """Get recent threats"""
    return db.query(ThreatLog).order_by(ThreatLog.timestamp.desc()).limit(limit).all()

def get_threats_by_severity(db: Session, severity: str):
    """Get threats by severity level"""
    return db.query(ThreatLog).filter(ThreatLog.severity == severity).all()

# Vulnerability Queries
def save_vulnerability(db: Session, vuln_data: dict):
    """Save a vulnerability"""
    vuln = Vulnerability(**vuln_data)
    db.add(vuln)
    db.commit()
    db.refresh(vuln)
    return vuln

def get_all_vulnerabilities(db: Session):
    """Get all vulnerabilities"""
    return db.query(Vulnerability).all()

def update_vulnerability_status(db: Session, vuln_id: int, status: str):
    """Update vulnerability status"""
    vuln = db.query(Vulnerability).filter(Vulnerability.id == vuln_id).first()
    if vuln:
        vuln.status = status
        db.commit()
    return vuln

# Recommendation Queries
def save_recommendation(db: Session, rec_data: dict):
    """Save a recommendation"""
    rec = Recommendation(**rec_data)
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec

def get_pending_recommendations(db: Session):
    """Get pending recommendations"""
    return db.query(Recommendation).filter(Recommendation.status == "pending").all()

def update_recommendation_status(db: Session, rec_id: int, status: str):
    """Update recommendation status"""
    rec = db.query(Recommendation).filter(Recommendation.id == rec_id).first()
    if rec:
        rec.status = status
        db.commit()
    return rec

# Agent Status Queries
def update_agent_status(db: Session, agent_name: str, status: str, threats_found: int = None):
    """Update agent status"""
    agent = db.query(AgentStatus).filter(AgentStatus.agent_name == agent_name).first()
    if agent:
        agent.status = status
        agent.last_scan = datetime.now()
        if threats_found is not None:
            agent.threats_found = threats_found
    else:
        agent = AgentStatus(agent_name=agent_name, status=status, last_scan=datetime.now())
        db.add(agent)
    db.commit()
    return agent

def get_all_agent_status(db: Session):
    """Get all agent statuses"""
    return db.query(AgentStatus).all()

# Statistics Queries
def get_threat_stats(db: Session):
    """Get threat statistics"""
    total = db.query(ThreatLog).count()
    critical = db.query(ThreatLog).filter(ThreatLog.severity == "critical").count()
    high = db.query(ThreatLog).filter(ThreatLog.severity == "high").count()
    medium = db.query(ThreatLog).filter(ThreatLog.severity == "medium").count()
    low = db.query(ThreatLog).filter(ThreatLog.severity == "low").count()
    
    last_24h = db.query(ThreatLog).filter(
        ThreatLog.timestamp >= datetime.now() - timedelta(hours=24)
    ).count()
    
    return {
        "total": total,
        "critical": critical,
        "high": high,
        "medium": medium,
        "low": low,
        "last_24h": last_24h
    }