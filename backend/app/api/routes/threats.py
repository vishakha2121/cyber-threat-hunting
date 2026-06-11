from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db_connection import get_db
from app.database.queries import get_recent_threats, get_threats_by_severity

router = APIRouter()

@router.get("/recent")
async def get_recent_threats_api(limit: int = 50, db: Session = Depends(get_db)):
    """Get recent threats"""
    threats = get_recent_threats(db, limit)
    
    return {
        "threats": [
            {
                "id": t.id,
                "timestamp": t.timestamp.isoformat(),
                "source": t.source,
                "message": t.message,
                "severity": t.severity,
                "is_blocked": t.is_blocked
            }
            for t in threats
        ]
    }

@router.get("/severity/{severity}")
async def get_threats_by_severity_api(severity: str, db: Session = Depends(get_db)):
    """Get threats by severity level"""
    threats = get_threats_by_severity(db, severity)
    
    return {
        "severity": severity,
        "count": len(threats),
        "threats": [
            {
                "id": t.id,
                "timestamp": t.timestamp.isoformat(),
                "message": t.message,
                "source": t.source
            }
            for t in threats
        ]
    }

@router.get("/summary")
async def get_threat_summary(db: Session = Depends(get_db)):
    """Get threat summary"""
    from app.services.threat_hunting_service import ThreatHuntingService
    service = ThreatHuntingService()
    summary = service.get_threat_summary(db)
    return summary