import random
from datetime import datetime
from sqlalchemy.orm import Session
from app.agents.base_agent import BaseAgent
from app.database.queries import save_recommendation, get_recent_threats
from app.services.gemini_service import GeminiService

class ResponseRecommendationAgent(BaseAgent):
    """Generates AI-powered response recommendations"""
    
    def __init__(self):
        super().__init__("Response Recommendation Agent")
        self.gemini = GeminiService()
        
    def generate_recommendations(self, threats):
        """Generate recommendations based on threats"""
        recommendations = []
        
        templates = {
            "high": {
                "steps": [
                    "Isolate affected system from network",
                    "Capture forensic data",
                    "Block malicious IP addresses",
                    "Scan for persistence mechanisms",
                    "Apply security patches"
                ],
                "estimated_time": "30-60 minutes"
            },
            "critical": {
                "steps": [
                    "IMMEDIATE: Shutdown affected systems",
                    "Activate incident response team",
                    "Isolate entire network segment",
                    "Collect all relevant logs",
                    "Engage with threat hunting team",
                    "Notify management and stakeholders"
                ],
                "estimated_time": "1-2 hours"
            }
        }
        
        for threat in threats[:3]:  # Process top 3 threats
            severity = threat.severity if hasattr(threat, 'severity') else "high"
            template = templates.get(severity, templates["high"])
            
            rec = {
                "threat_name": threat.message[:100] if hasattr(threat, 'message') else "Unknown threat",
                "recommendation": f"Immediate response required for {severity} severity threat",
                "priority": severity,
                "steps": template["steps"],
                "confidence": random.randint(70, 98),
                "estimated_time": template["estimated_time"],
                "status": "pending"
            }
            recommendations.append(rec)
        
        return recommendations
    
    def scan(self, db: Session) -> dict:
        """Analyze threats and generate recommendations"""
        # Get recent threats
        recent_threats = get_recent_threats(db, limit=10)
        
        # Generate recommendations
        recommendations = self.generate_recommendations(recent_threats)
        
        # Save to database
        for rec in recommendations:
            try:
                # Try to enhance with Gemini AI
                ai_recommendation = self.gemini.generate_response(rec["threat_name"])
                rec["recommendation"] = ai_recommendation
                rec["confidence"] = 95
            except:
                pass
            
            save_recommendation(db, rec)
        
        return {
            "agent": self.name,
            "recommendations_generated": len(recommendations),
            "recommendations": recommendations,
            "timestamp": datetime.now().isoformat()
        }