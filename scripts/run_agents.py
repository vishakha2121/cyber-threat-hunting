#!/usr/bin/env python3
"""
Manual trigger script for running all threat hunting agents
Usage: python scripts/run_agents.py
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.threat_hunting_service import ThreatHuntingService
from app.database.db_connection import SessionLocal
from datetime import datetime

def run_all_agents():
    """Manually trigger all agents"""
    print("=" * 60)
    print("🦅 ThreatHunt AI - Manual Agent Trigger")
    print("=" * 60)
    print(f"Started at: {datetime.now()}\n")
    
    service = ThreatHuntingService()
    db = SessionLocal()
    
    try:
        result = service.run_all_agents(db)
        
        print("✅ Execution Results:\n")
        for agent_name, agent_result in result['results'].items():
            print(f"  🤖 {agent_name.replace('_', ' ').title()}:")
            print(f"     - Threats Found: {agent_result.get('threats_found', 0)}")
            if 'logs_processed' in agent_result:
                print(f"     - Logs Processed: {agent_result['logs_processed']}")
            if 'vulnerabilities_found' in agent_result:
                print(f"     - Vulnerabilities: {agent_result['vulnerabilities_found']}")
            if 'recommendations_generated' in agent_result:
                print(f"     - Recommendations: {agent_result['recommendations_generated']}")
            print()
        
        print(f"✅ All agents executed successfully!")
        print(f"Completed at: {datetime.now()}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return 1
    finally:
        db.close()
    
    return 0

def run_specific_agent(agent_name):
    """Run a specific agent by name"""
    valid_agents = ['log_monitor', 'threat_intel', 'vuln_mapper', 'response_recommender']
    
    if agent_name not in valid_agents:
        print(f"❌ Invalid agent name. Choose from: {valid_agents}")
        return 1
    
    service = ThreatHuntingService()
    db = SessionLocal()
    
    try:
        result = service.run_specific_agent(agent_name, db)
        print(f"✅ {agent_name} executed successfully!")
        print(f"   Result: {result}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return 1
    finally:
        db.close()
    
    return 0

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--agent" and len(sys.argv) > 2:
            sys.exit(run_specific_agent(sys.argv[2]))
        else:
            print("Usage:")
            print("  python scripts/run_agents.py           # Run all agents")
            print("  python scripts/run_agents.py --agent log_monitor  # Run specific agent")
            sys.exit(1)
    else:
        sys.exit(run_all_agents())