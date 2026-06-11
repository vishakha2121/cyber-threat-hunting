import google.generativeai as genai
from app.config import config
import random

class GeminiService:
    """Service for interacting with Google's Gemini API"""
    
    def __init__(self):
        self.api_key = config.GEMINI_API_KEY
        self.enabled = bool(self.api_key and self.api_key != "your_gemini_api_key_here")
        
        if self.enabled:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro')
            print("✅ Gemini AI Service initialized")
        else:
            print("⚠️ Gemini API key not configured - using mock responses")
    
    def analyze_threat(self, threat_description: str) -> str:
        """Analyze threat using Gemini AI"""
        if not self.enabled:
            return self._mock_threat_analysis(threat_description)
        
        try:
            prompt = f"""Analyze this cybersecurity threat and provide:
            1. Threat severity (Low/Medium/High/Critical)
            2. Potential impact
            3. Recommended immediate actions
            
            Threat: {threat_description}
            
            Response format: Keep it concise, max 150 words."""
            
            response = self.model.generate_content(prompt)
            return response.text
        
        except Exception as e:
            print(f"Gemini API error: {e}")
            return self._mock_threat_analysis(threat_description)
    
    def generate_response(self, threat_name: str) -> str:
        """Generate response recommendation using Gemini AI"""
        if not self.enabled:
            return self._mock_response_recommendation(threat_name)
        
        try:
            prompt = f"""Create a step-by-step incident response plan for:
            Threat: {threat_name}
            
            Include:
            1. Immediate containment steps
            2. Eradication procedures
            3. Recovery actions
            4. Prevention measures
            
            Keep response practical and actionable."""
            
            response = self.model.generate_content(prompt)
            return response.text
        
        except Exception as e:
            print(f"Gemini API error: {e}")
            return self._mock_response_recommendation(threat_name)
    
    def _mock_threat_analysis(self, threat_description: str) -> str:
        """Mock threat analysis when Gemini is unavailable"""
        severities = ["Low", "Medium", "High", "Critical"]
        impacts = ["Limited to single system", "Multiple systems affected", "Potential data breach", "Critical infrastructure compromise"]
        
        return f"""Threat Analysis:
        • Severity: {random.choice(severities)}
        • Impact: {random.choice(impacts)}
        • Recommended Action: Isolate affected systems and investigate immediately.
        • Timeline: Respond within {random.randint(15, 60)} minutes"""
    
    def _mock_response_recommendation(self, threat_name: str) -> str:
        """Mock response recommendation when Gemini is unavailable"""
        return f"""Incident Response Plan for {threat_name}:
        
        1. IMMEDIATE CONTAINMENT:
           - Isolate affected systems
           - Block malicious IPs
           - Disable compromised accounts
        
        2. ERADICATION:
           - Remove malicious files
           - Kill malicious processes
           - Apply security patches
        
        3. RECOVERY:
           - Restore from clean backups
           - Verify system integrity
           - Monitor for reinfection
        
        4. PREVENTION:
           - Update security policies
           - Enhance monitoring rules
           - Conduct security training"""