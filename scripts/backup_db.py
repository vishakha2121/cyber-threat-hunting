#!/usr/bin/env python3
"""
Database Backup Script for ThreatHunt AI
Creates backups of SQLite database
Usage: python scripts/backup_db.py
"""

import os
import shutil
import sqlite3
from datetime import datetime
import sys
import gzip

# Configuration
DB_PATH = "threat_hunting.db"
BACKUP_DIR = "backups"
MAX_BACKUPS = 10

def ensure_backup_dir():
    """Create backup directory if it doesn't exist"""
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
        print(f"✅ Created backup directory: {BACKUP_DIR}")

def get_backup_filename():
    """Generate backup filename with timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"threat_hunting_backup_{timestamp}.db"

def compress_backup(backup_path):
    """Compress backup file with gzip"""
    compressed_path = backup_path + '.gz'
    with open(backup_path, 'rb') as f_in:
        with gzip.open(compressed_path, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
    
    # Remove original uncompressed file
    os.remove(backup_path)
    return compressed_path

def cleanup_old_backups():
    """Keep only MAX_BACKUPS recent backups"""
    backups = [f for f in os.listdir(BACKUP_DIR) if f.startswith("threat_hunting_backup_")]
    backups.sort(reverse=True)
    
    for old_backup in backups[MAX_BACKUPS:]:
        os.remove(os.path.join(BACKUP_DIR, old_backup))
        print(f"🗑️ Removed old backup: {old_backup}")

def backup_database(compress=True):
    """Create a backup of the database"""
    print("=" * 60)
    print("💾 ThreatHunt AI - Database Backup")
    print("=" * 60)
    print(f"Started at: {datetime.now()}\n")
    
    # Check if database exists
    if not os.path.exists(DB_PATH):
        print(f"❌ Database not found at {DB_PATH}")
        return False
    
    # Get original size
    original_size = os.path.getsize(DB_PATH)
    print(f"📊 Original database size: {original_size / 1024:.2f} KB")
    
    # Create backup
    ensure_backup_dir()
    backup_filename = get_backup_filename()
    backup_path = os.path.join(BACKUP_DIR, backup_filename)
    
    try:
        # Use sqlite3 backup API for consistent backup
        source_conn = sqlite3.connect(DB_PATH)
        dest_conn = sqlite3.connect(backup_path)
        
        source_conn.backup(dest_conn)
        
        source_conn.close()
        dest_conn.close()
        
        print(f"✅ Backup created: {backup_filename}")
        
        # Compress if requested
        if compress:
            compressed_path = compress_backup(backup_path)
            compressed_size = os.path.getsize(compressed_path)
            print(f"📦 Compressed size: {compressed_size / 1024:.2f} KB")
            print(f"✅ Compressed backup: {os.path.basename(compressed_path)}")
        
        # Cleanup old backups
        cleanup_old_backups()
        
        print(f"\n✅ Backup completed successfully!")
        print(f"📁 Backup location: {os.path.abspath(BACKUP_DIR)}")
        return True
        
    except Exception as e:
        print(f"❌ Backup failed: {str(e)}")
        return False

def restore_backup(backup_file):
    """Restore database from backup"""
    print("=" * 60)
    print("🔄 ThreatHunt AI - Database Restore")
    print("=" * 60)
    
    backup_path = os.path.join(BACKUP_DIR, backup_file)
    
    # Check if backup exists
    if not os.path.exists(backup_path):
        # Try with .gz extension
        backup_path_gz = backup_path + '.gz'
        if os.path.exists(backup_path_gz):
            backup_path = backup_path_gz
        else:
            print(f"❌ Backup not found: {backup_file}")
            return False
    
    # Handle compressed backups
    if backup_path.endswith('.gz'):
        import gzip
        temp_path = backup_path.replace('.gz', '')
        print(f"📦 Decompressing backup...")
        with gzip.open(backup_path, 'rb') as f_in:
            with open(temp_path, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        backup_path = temp_path
    
    # Create backup of current database before restore
    if os.path.exists(DB_PATH):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pre_restore_backup = f"{BACKUP_DIR}/pre_restore_backup_{timestamp}.db"
        shutil.copy2(DB_PATH, pre_restore_backup)
        print(f"💾 Created pre-restore backup: {os.path.basename(pre_restore_backup)}")
    
    # Restore
    try:
        shutil.copy2(backup_path, DB_PATH)
        print(f"✅ Database restored from: {backup_file}")
        return True
    except Exception as e:
        print(f"❌ Restore failed: {str(e)}")
        return False

def list_backups():
    """List all available backups"""
    ensure_backup_dir()
    
    backups = [f for f in os.listdir(BACKUP_DIR) if f.startswith("threat_hunting_backup_")]
    
    if not backups:
        print("📭 No backups found")
        return
    
    backups.sort(reverse=True)
    
    print("\n📋 Available Backups:")
    print("-" * 60)
    for i, backup in enumerate(backups, 1):
        size = os.path.getsize(os.path.join(BACKUP_DIR, backup))
        print(f"  {i}. {backup} ({size / 1024:.2f} KB)")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--list":
            list_backups()
        elif sys.argv[1] == "--restore" and len(sys.argv) > 2:
            restore_backup(sys.argv[2])
        else:
            print("Usage:")
            print("  python scripts/backup_db.py              # Create backup")
            print("  python scripts/backup_db.py --list       # List backups")
            print("  python scripts/backup_db.py --restore <filename>  # Restore backup")
    else:
        backup_database(compress=True)