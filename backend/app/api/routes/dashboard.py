from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db_connection import get_db
from app.database.queries import get_threat_stats, get_all_agent_status
from app.services.threat_hunting_service import ThreatHuntingService

router = APIRouter()

@router.get("/stats")
async def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    stats = get_threat_stats(db)
    agents = get_all_agent_status(db)
    
    return {
        "totalThreats": stats["total"],
        "blockedAttacks": stats["total"] - stats["critical"] - stats["high"],
        "activeAgents": len([a for a in agents if a.status == "active"]),
        "responseTime": 2.4,  # Average response time in seconds
        "criticalThreats": stats["critical"],
        "highThreats": stats["high"],
        "mediumThreats": stats["medium"],
        "lowThreats": stats["low"]
    }

@router.get("/threat-timeline")
async def get_threat_timeline(db: Session = Depends(get_db)):
    """Get threat timeline data for charts"""
    # Return mock data for charts
    return {
        "timeline": [
            {"time": "00:00", "threats": 4, "blocked": 3},
            {"time": "04:00", "threats": 7, "blocked": 6},
            {"time": "08:00", "threats": 12, "blocked": 10},
            {"time": "12:00", "threats": 15, "blocked": 13},
            {"time": "16:00", "threats": 9, "blocked": 8},
            {"time": "20:00", "threats": 6, "blocked": 5}
        ],
        "threatTypes": [
            {"name": "Malware", "value": 35},
            {"name": "Phishing", "value": 28},
            {"name": "DDoS", "value": 20},
            {"name": "Ransomware", "value": 17}
        ]
    }

@router.get("/agent-status")
async def get_agent_status(db: Session = Depends(get_db)):
    """Get all agent statuses"""
    agents = get_all_agent_status(db)
    
    if not agents:
        # Return mock data if no agents in DB
        return [
            {"name": "Log Monitor", "status": "active", "lastScan": "2s ago", "threats": 23},
            {"name": "Threat Intelligence", "status": "active", "lastScan": "5s ago", "threats": 45},
            {"name": "Vulnerability Mapper", "status": "warning", "lastScan": "10s ago", "threats": 12},
            {"name": "Response Recommender", "status": "active", "lastScan": "3s ago", "threats": 8}
        ]
    
    return [
        {
            "name": a.agent_name,
            "status": a.status,
            "lastScan": f"{(a.last_scan)}",
            "threats": a.threats_found
        }
        for a in agents
    ]