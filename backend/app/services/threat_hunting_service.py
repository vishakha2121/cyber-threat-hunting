from typing import List, Dict
from sqlalchemy.orm import Session
from app.database.queries import get_recent_threats, get_threat_stats
from app.agents import LogMonitorAgent, ThreatIntelAgent, VulnerabilityMappingAgent, ResponseRecommendationAgent

class ThreatHuntingService:
    """Orchestrates all threat hunting agents"""
    
    def __init__(self):
        self.agents = {
            "log_monitor": LogMonitorAgent(),
            "threat_intel": ThreatIntelAgent(),
            "vuln_mapper": VulnerabilityMappingAgent(),
            "response_recommender": ResponseRecommendationAgent()
        }
    
    def run_all_agents(self, db: Session) -> Dict:
        """Execute all threat hunting agents"""
        results = {}
        
        for agent_name, agent in self.agents.items():
            results[agent_name] = agent.run()
        
        return {
            "status": "success",
            "agents_executed": len(self.agents),
            "results": results
        }
    
    def run_specific_agent(self, agent_name: str, db: Session) -> Dict:
        """Run a specific agent"""
        if agent_name in self.agents:
            result = self.agents[agent_name].run()
            return {"status": "success", "result": result}
        else:
            return {"status": "error", "message": f"Agent '{agent_name}' not found"}
    
    def get_threat_summary(self, db: Session) -> Dict:
        """Get comprehensive threat summary"""
        stats = get_threat_stats(db)
        recent_threats = get_recent_threats(db, limit=20)
        
        return {
            "statistics": stats,
            "recent_threats": [
                {
                    "id": t.id,
                    "timestamp": t.timestamp.isoformat(),
                    "message": t.message,
                    "severity": t.severity,
                    "source": t.source
                }
                for t in recent_threats
            ],
            "alert_level": self._calculate_alert_level(stats)
        }
    
    def _calculate_alert_level(self, stats: Dict) -> str:
        """Calculate overall alert level based on threats"""
        if stats["critical"] > 5 or stats["high"] > 10:
            return "critical"
        elif stats["high"] > 5 or stats["critical"] > 0:
            return "high"
        elif stats["medium"] > 10:
            return "medium"
        else:
            return "low"