from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db_connection import get_db
from app.services.report_service import ReportService

router = APIRouter()
report_service = ReportService()

@router.get("/daily")
async def get_daily_report(db: Session = Depends(get_db)):
    """Generate daily security report"""
    report = report_service.generate_daily_report(db)
    return report

@router.get("/weekly")
async def get_weekly_report(db: Session = Depends(get_db)):
    """Generate weekly security report"""
    report = report_service.generate_weekly_report(db)
    return report

@router.get("/download/{report_id}")
async def download_report(report_id: str):
    """Download a report (mock implementation)"""
    # In production, this would generate a PDF
    return {"message": f"Report {report_id} downloaded", "url": f"/reports/{report_id}.pdf"}