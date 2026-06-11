import pytest
from app.database.db_connection import init_db, get_db
from app.database.models import ThreatLog, Vulnerability

def test_database_connection():
    """Test database connection"""
    init_db()
    db = next(get_db())
    assert db is not None
    db.close()

def test_create_threat_log():
    """Test creating a threat log"""
    db = next(get_db())
    
    threat = ThreatLog(
        source="test",
        message="Test threat",
        severity="medium",
        ip_address="192.168.1.1"
    )
    
    db.add(threat)
    db.commit()
    
    assert threat.id is not None
    db.close()

def test_create_vulnerability():
    """Test creating a vulnerability"""
    db = next(get_db())
    
    vuln = Vulnerability(
        cve_id="CVE-2024-TEST",
        description="Test vulnerability",
        cvss_score=7.5,
        severity="high"
    )
    
    db.add(vuln)
    db.commit()
    
    assert vuln.id is not None
    db.close()

if __name__ == "__main__":
    test_database_connection()
    print("✅ Database tests passed!")