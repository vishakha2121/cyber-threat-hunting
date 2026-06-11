import random
from datetime import datetime
from sqlalchemy.orm import Session
from app.agents.base_agent import BaseAgent
from app.database.queries import save_vulnerability

class VulnerabilityMappingAgent(BaseAgent):
    """Maps vulnerabilities to assets and systems"""
    
    def __init__(self):
        super().__init__("Vulnerability Mapping Agent")
        
    def get_mock_vulnerabilities(self):
        """Generate mock vulnerability data"""
        vulns = [
            {
                "cve_id": f"CVE-2024-{random.randint(1000, 9999)}",
                "description": "Remote code execution vulnerability in authentication module",
                "cvss_score": round(random.uniform(5.0, 10.0), 1),
                "severity": random.choice(["medium", "high", "critical"]),
                "affected_systems": "Web servers running Apache 2.4",
                "remediation": "Update to version 2.4.58 or apply patch"
            },
            {
                "cve_id": f"CVE-2024-{random.randint(1000, 9999)}",
                "description": "SQL injection in user input validation",
                "cvss_score": round(random.uniform(6.0, 9.5), 1),
                "severity": random.choice(["high", "critical"]),
                "affected_systems": "Database servers with MySQL 8.0",
                "remediation": "Implement parameterized queries"
            },
            {
                "cve_id": f"CVE-2024-{random.randint(1000, 9999)}",
                "description": "Cross-site scripting vulnerability",
                "cvss_score": round(random.uniform(4.0, 7.5), 1),
                "severity": random.choice(["medium", "high"]),
                "affected_systems": "Web applications",
                "remediation": "Implement input sanitization"
            }
        ]
        return random.sample(vulns, random.randint(1, 2))
    
    def scan(self, db: Session) -> dict:
        """Scan for vulnerabilities and map them"""
        vulnerabilities = self.get_mock_vulnerabilities()
        
        for vuln in vulnerabilities:
            # Determine status based on severity
            vuln["status"] = "open" if vuln["severity"] in ["high", "critical"] else "in_progress"
            save_vulnerability(db, vuln)
        
        return {
            "agent": self.name,
            "vulnerabilities_found": len(vulnerabilities),
            "vulnerabilities": vulnerabilities,
            "timestamp": datetime.now().isoformat()
        }