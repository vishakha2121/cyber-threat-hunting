import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "ThreatHunt AI" in response.json()["message"]

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_dashboard_stats():
    """Test dashboard stats endpoint"""
    response = client.get("/api/dashboard/stats")
    assert response.status_code == 200
    assert "totalThreats" in response.json()

def test_agents_endpoint():
    """Test agents endpoint"""
    response = client.get("/api/agents/vulnerabilities")
    assert response.status_code == 200

if __name__ == "__main__":
    test_root_endpoint()
    test_health_check()
    test_dashboard_stats()
    print("✅ All API tests passed!")