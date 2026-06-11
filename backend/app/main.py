from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Import routers
from app.api.routes import auth, dashboard, agents, threats, reports
from app.scheduler.job_scheduler import start_scheduler, stop_scheduler
from app.database.db_connection import init_db

# Create FastAPI app
app = FastAPI(
    title="ThreatHunt AI - Cybersecurity Platform",
    description="Autonomous Threat Hunting Agents API",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(agents.router, prefix="/api/agents", tags=["Agents"])
app.include_router(threats.router, prefix="/api/threats", tags=["Threats"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reports"])

@app.on_event("startup")
async def startup_event():
    """Initialize database and start scheduler on startup"""
    init_db()
    start_scheduler()
    print("🚀 ThreatHunt AI Backend Started Successfully")
    print("📡 API Documentation: http://localhost:8000/docs")

@app.on_event("shutdown")
async def shutdown_event():
    """Stop scheduler on shutdown"""
    stop_scheduler()
    print("👋 ThreatHunt AI Backend Shutting Down")

@app.get("/")
async def root():
    return {
        "message": "ThreatHunt AI Cybersecurity Platform",
        "version": "1.0.0",
        "status": "active",
        "agents": ["Log Monitor", "Threat Intelligence", "Vulnerability Mapper", "Response Recommender"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ThreatHunt AI"}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )