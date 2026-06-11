from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, JSON
from sqlalchemy.sql import func
from app.database.db_connection import Base

class ThreatLog(Base):
    __tablename__ = "threat_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, server_default=func.now())
    source = Column(String(100))
    message = Column(Text)
    severity = Column(String(20))  # low, medium, high, critical
    is_blocked = Column(Boolean, default=False)
    ip_address = Column(String(45))
    user_agent = Column(String(500))
    
class Vulnerability(Base):
    __tablename__ = "vulnerabilities"
    
    id = Column(Integer, primary_key=True, index=True)
    cve_id = Column(String(50), unique=True, index=True)
    description = Column(Text)
    cvss_score = Column(Float)
    severity = Column(String(20))
    affected_systems = Column(Text)
    remediation = Column(Text)
    status = Column(String(20), default="open")  # open, in_progress, resolved
    discovered_date = Column(DateTime, server_default=func.now())
    
class Recommendation(Base):
    __tablename__ = "recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    threat_name = Column(String(200))
    recommendation = Column(Text)
    priority = Column(String(20))  # low, medium, high, critical
    steps = Column(JSON)  # List of steps
    confidence = Column(Integer)  # 0-100
    estimated_time = Column(String(50))
    status = Column(String(20), default="pending")  # pending, executed, failed
    created_at = Column(DateTime, server_default=func.now())
    
class AgentStatus(Base):
    __tablename__ = "agent_status"
    
    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String(100), unique=True)
    status = Column(String(20), default="inactive")  # active, inactive, warning, error
    last_scan = Column(DateTime)
    threats_found = Column(Integer, default=0)
    last_message = Column(Text)
    
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(200))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())