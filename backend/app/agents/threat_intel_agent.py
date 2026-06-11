import random
from datetime import datetime
from sqlalchemy.orm import Session
from app.agents.base_agent import BaseAgent
from app.services.gemini_service import GeminiService

class ThreatIntelAgent(BaseAgent):
    """Gathers threat intelligence from various sources"""
    
    def __init__(self):
        super().__init__("Threat Intelligence Agent")
        self.gemini = GeminiService()
        
    def get_mock_threat_intel(self):
        """Generate mock threat intelligence data"""
        threats = [
            {
                "name": "APT-42 Malware Campaign",
                "description": "New variant targeting financial institutions",
                "severity": "high",
                "affected_systems": "Windows Servers",
                "reference": "https://threatintel.com/apt-42"
            },
            {
                "name": "Log4j Exploitation",
                "description": "Active exploitation of Log4j vulnerability",
                "severity": "critical",
                "affected_systems": "Java-based applications",
                "reference": "https://threatintel.com/log4j"
            },
            {
                "name": "Ransomware-as-a-Service",
                "description": "New RaaS operation targeting SMBs",
                "severity": "high",
                "affected_systems": "Windows & Linux",
                "reference": "https://threatintel.com/raas"
            }
        ]
        return random.sample(threats, random.randint(1, 2))
    
    def scan(self, db: Session) -> dict:
        """Fetch and analyze threat intelligence"""
        threats = self.get_mock_threat_intel()
        
        # Enhance with Gemini AI if API key is available
        for threat in threats:
            try:
                ai_analysis = self.gemini.analyze_threat(threat["description"])
                threat["ai_analysis"] = ai_analysis
            except:
                threat["ai_analysis"] = "AI analysis unavailable"
        
        return {
            "agent": self.name,
            "threats_found": len(threats),
            "threats": threats,
            "timestamp": datetime.now().isoformat()
        }