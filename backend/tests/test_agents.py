import pytest
from app.agents.log_monitor_agent import LogMonitorAgent
from app.agents.threat_intel_agent import ThreatIntelAgent
from app.database.db_connection import SessionLocal

def test_log_monitor_agent():
    """Test log monitor agent"""
    agent = LogMonitorAgent()
    db = SessionLocal()
    
    result = agent.scan(db)
    
    assert result["agent"] == "Log Monitor Agent"
    assert "logs_processed" in result
    assert "threats_found" in result
    
    db.close()

def test_threat_intel_agent():
    """Test threat intel agent"""
    agent = ThreatIntelAgent()
    db = SessionLocal()
    
    result = agent.scan(db)
    
    assert result["agent"] == "Threat Intelligence Agent"
    assert "threats" in result
    
    db.close()

if __name__ == "__main__":
    test_log_monitor_agent()
    test_threat_intel_agent()
    print("✅ All agent tests passed!")