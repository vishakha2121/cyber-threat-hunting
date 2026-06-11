from abc import ABC, abstractmethod
from datetime import datetime
from sqlalchemy.orm import Session
from app.database.db_connection import SessionLocal
from app.database.queries import update_agent_status

class BaseAgent(ABC):
    """Abstract base class for all agents"""
    
    def __init__(self, name: str):
        self.name = name
        self.status = "inactive"
        self.last_run = None
        
    @abstractmethod
    def scan(self, db: Session) -> dict:
        """Execute the agent's main scanning logic"""
        pass
    
    def run(self):
        """Run the agent with status tracking"""
        db = SessionLocal()
        try:
            print(f"🤖 Running {self.name}...")
            result = self.scan(db)
            self.status = "active"
            self.last_run = datetime.now()
            
            # Update status in database
            update_agent_status(
                db, 
                self.name, 
                "active", 
                threats_found=result.get("threats_found", 0)
            )
            
            print(f"✅ {self.name} completed. Found {result.get('threats_found', 0)} threats")
            return result
            
        except Exception as e:
            print(f"❌ {self.name} failed: {str(e)}")
            self.status = "error"
            update_agent_status(db, self.name, "error")
            return {"error": str(e), "threats_found": 0}
        finally:
            db.close()
    
    def get_status(self):
        """Get agent status"""
        return {
            "name": self.name,
            "status": self.status,
            "last_run": self.last_run.isoformat() if self.last_run else None
        }