-- ============================================
-- Migration 001: Initial Database Setup
-- Version: 1.0
-- Date: 2024-01-01
-- ============================================

-- Create all tables
PRAGMA foreign_keys = ON;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(200) NOT NULL,
    role VARCHAR(20) DEFAULT 'user',
    is_active BOOLEAN DEFAULT 1,
    last_login DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Threat logs table
CREATE TABLE IF NOT EXISTS threat_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    source VARCHAR(100) NOT NULL,
    message TEXT NOT NULL,
    severity VARCHAR(20),
    is_blocked BOOLEAN DEFAULT 0,
    ip_address VARCHAR(45),
    user_agent VARCHAR(500),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Vulnerabilities table
CREATE TABLE IF NOT EXISTS vulnerabilities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cve_id VARCHAR(50) UNIQUE NOT NULL,
    description TEXT NOT NULL,
    cvss_score FLOAT,
    severity VARCHAR(20),
    affected_systems TEXT,
    remediation TEXT,
    status VARCHAR(20) DEFAULT 'open',
    discovered_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    resolved_date DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Recommendations table
CREATE TABLE IF NOT EXISTS recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    threat_name VARCHAR(200) NOT NULL,
    recommendation TEXT NOT NULL,
    priority VARCHAR(20),
    steps JSON,
    confidence INTEGER,
    estimated_time VARCHAR(50),
    status VARCHAR(20) DEFAULT 'pending',
    executed_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Agent status table
CREATE TABLE IF NOT EXISTS agent_status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_name VARCHAR(100) UNIQUE NOT NULL,
    status VARCHAR(20) DEFAULT 'inactive',
    last_scan DATETIME,
    threats_found INTEGER DEFAULT 0,
    last_message TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX idx_threat_logs_timestamp ON threat_logs(timestamp);
CREATE INDEX idx_threat_logs_severity ON threat_logs(severity);
CREATE INDEX idx_vulnerabilities_cve_id ON vulnerabilities(cve_id);
CREATE INDEX idx_recommendations_priority ON recommendations(priority);

-- Insert default admin user (password: admin123)
INSERT OR IGNORE INTO users (username, email, hashed_password, role) 
VALUES ('admin', 'admin@threathunt.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.VTtY8T2UvWqHOK', 'admin');

-- Insert initial agent records
INSERT OR IGNORE INTO agent_status (agent_name, status) VALUES 
('Log Monitor Agent', 'inactive'),
('Threat Intelligence Agent', 'inactive'),
('Vulnerability Mapper Agent', 'inactive'),
('Response Recommendation Agent', 'inactive');

-- Migration completed
SELECT 'Migration 001 completed successfully!' as status;