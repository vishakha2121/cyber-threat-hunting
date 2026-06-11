import schedule
import time
import threading
from app.services.threat_hunting_service import ThreatHuntingService
from app.database.db_connection import SessionLocal

threat_service = ThreatHuntingService()
scheduler_running = False

def run_agents_job():
    """Job to run all agents periodically"""
    print("🔄 Running scheduled threat hunting...")
    db = SessionLocal()
    try:
        result = threat_service.run_all_agents(db)
        print(f"✅ Scheduled run complete: {result['results'].keys()}")
    except Exception as e:
        print(f"❌ Scheduled run failed: {e}")
    finally:
        db.close()

def start_scheduler():
    """Start the background scheduler"""
    global scheduler_running
    
    # Schedule agents to run every 30 seconds (for practice/demo)
    schedule.every(30).seconds.do(run_agents_job)
    
    # Also schedule hourly jobs
    schedule.every().hour.do(run_agents_job)
    
    def run_continuously():
        global scheduler_running
        scheduler_running = True
        while scheduler_running:
            schedule.run_pending()
            time.sleep(1)
    
    # Start scheduler in background thread
    scheduler_thread = threading.Thread(target=run_continuously, daemon=True)
    scheduler_thread.start()
    print("⏰ Job scheduler started (agents run every 30 seconds)")

def stop_scheduler():
    """Stop the background scheduler"""
    global scheduler_running
    scheduler_running = False
    print("⏰ Job scheduler stopped")

def run_scheduled_jobs():
    """Manually trigger scheduled jobs (for testing)"""
    run_agents_job()