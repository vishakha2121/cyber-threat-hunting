from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db_connection import get_db
from app.services.threat_hunting_service import ThreatHuntingService

router = APIRouter()
threat_service = ThreatHuntingService()

@router.get("/log-monitor")
async def run_log_monitor(db: Session = Depends(get_db)):
    """Execute Log Monitor Agent"""
    result = threat_service.run_specific_agent("log_monitor", db)
    if result["status"] == "success":
        return result["result"]
    raise HTTPException(status_code=500, detail=result["message"])

@router.get("/threat-intel")
async def run_threat_intel(db: Session = Depends(get_db)):
    """Execute Threat Intelligence Agent"""
    result = threat_service.run_specific_agent("threat_intel", db)
    if result["status"] == "success":
        return result["result"]
    raise HTTPException(status_code=500, detail=result["message"])

@router.get("/vulnerabilities")
async def get_vulnerabilities(db: Session = Depends(get_db)):
    """Get all vulnerabilities"""
    from app.database.queries import get_all_vulnerabilities
    vulns = get_all_vulnerabilities(db)
    
    if not vulns:
        # Return mock data
        return {
            "vulnerabilities": [
                {"cve_id": "CVE-2024-1001", "description": "SQL Injection", "cvss_score": 8.5, "status": "open"},
                {"cve_id": "CVE-2024-1002", "description": "XSS Vulnerability", "cvss_score": 6.5, "status": "in_progress"},
                {"cve_id": "CVE-2024-1003", "description": "RCE", "cvss_score": 9.8, "status": "open"}
            ]
        }
    
    return {"vulnerabilities": [{"cve_id": v.cve_id, "description": v.description, "cvss_score": v.cvss_score, "status": v.status} for v in vulns]}

@router.get("/recommendations")
async def get_recommendations(db: Session = Depends(get_db)):
    """Get response recommendations"""
    from app.database.queries import get_pending_recommendations
    recs = get_pending_recommendations(db)
    
    if not recs:
        return {"recommendations": []}
    
    return {
        "recommendations": [
            {
                "id": r.id,
                "threat_name": r.threat_name,
                "recommendation": r.recommendation,
                "priority": r.priority,
                "steps": r.steps,
                "confidence": r.confidence,
                "estimated_time": r.estimated_time
            }
            for r in recs
        ]
    }

@router.post("/execute/{recommendation_id}")
async def execute_recommendation(recommendation_id: int, db: Session = Depends(get_db)):
    """Execute a recommendation action"""
    from app.database.queries import update_recommendation_status
    result = update_recommendation_status(db, recommendation_id, "executed")
    
    if result:
        return {"status": "success", "message": f"Recommendation {recommendation_id} executed"}
    return {"status": "error", "message": "Recommendation not found"}

@router.post("/run-all")
async def run_all_agents(db: Session = Depends(get_db)):
    """Run all threat hunting agents"""
    result = threat_service.run_all_agents(db)
    return result