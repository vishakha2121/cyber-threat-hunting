-- ============================================
-- ThreatHunt AI - Complete Database Schema
-- ============================================

-- Enable foreign keys for SQLite
PRAGMA foreign_keys = ON;

-- ============================================
-- TABLE: threat_logs
-- Stores all security logs and threats
-- ============================================
CREATE TABLE IF NOT EXISTS threat_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    source VARCHAR(100) NOT NULL,
    message TEXT NOT NULL,
    severity VARCHAR(20) CHECK(severity IN ('low', 'medium', 'high', 'critical')),
    is_blocked BOOLEAN DEFAULT 0,
    ip_address VARCHAR(45),
    user_agent VARCHAR(500),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX idx_threat_logs_timestamp ON threat_logs(timestamp);
CREATE INDEX idx_threat_logs_severity ON threat_logs(severity);
CREATE INDEX idx_threat_logs_source ON threat_logs(source);

-- ============================================
-- TABLE: vulnerabilities
-- Stores discovered vulnerabilities (CVE)
-- ============================================
CREATE TABLE IF NOT EXISTS vulnerabilities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cve_id VARCHAR(50) UNIQUE NOT NULL,
    description TEXT NOT NULL,
    cvss_score FLOAT,
    severity VARCHAR(20) CHECK(severity IN ('low', 'medium', 'high', 'critical')),
    affected_systems TEXT,
    remediation TEXT,
    status VARCHAR(20) DEFAULT 'open' CHECK(status IN ('open', 'in_progress', 'resolved', 'false_positive')),
    discovered_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    resolved_date DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_vulnerabilities_cve_id ON vulnerabilities(cve_id);
CREATE INDEX idx_vulnerabilities_severity ON vulnerabilities(severity);
CREATE INDEX idx_vulnerabilities_status ON vulnerabilities(status);

-- ============================================
-- TABLE: recommendations
-- Stores AI-generated response recommendations
-- ============================================
CREATE TABLE IF NOT EXISTS recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    threat_name VARCHAR(200) NOT NULL,
    recommendation TEXT NOT NULL,
    priority VARCHAR(20) CHECK(priority IN ('low', 'medium', 'high', 'critical')),
    steps JSON,
    confidence INTEGER CHECK(confidence >= 0 AND confidence <= 100),
    estimated_time VARCHAR(50),
    status VARCHAR(20) DEFAULT 'pending' CHECK(status IN ('pending', 'executed', 'failed', 'dismissed')),
    executed_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_recommendations_priority ON recommendations(priority);
CREATE INDEX idx_recommendations_status ON recommendations(status);

-- ============================================
-- TABLE: agent_status
-- Tracks status of all hunting agents
-- ============================================
CREATE TABLE IF NOT EXISTS agent_status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_name VARCHAR(100) UNIQUE NOT NULL,
    status VARCHAR(20) DEFAULT 'inactive' CHECK(status IN ('active', 'inactive', 'warning', 'error')),
    last_scan DATETIME,
    threats_found INTEGER DEFAULT 0,
    last_message TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- TABLE: users
-- Stores user accounts (for future auth)
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(200) NOT NULL,
    role VARCHAR(20) DEFAULT 'user' CHECK(role IN ('admin', 'user', 'viewer')),
    is_active BOOLEAN DEFAULT 1,
    last_login DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_email ON users(email);

-- ============================================
-- TABLE: alerts
-- Stores security alerts
-- ============================================
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    severity VARCHAR(20) CHECK(severity IN ('info', 'warning', 'error', 'critical')),
    source VARCHAR(100),
    status VARCHAR(20) DEFAULT 'active' CHECK(status IN ('active', 'acknowledged', 'resolved')),
    acknowledged_by VARCHAR(50),
    acknowledged_at DATETIME,
    resolved_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_alerts_severity ON alerts(severity);
CREATE INDEX idx_alerts_status ON alerts(status);

-- ============================================
-- TABLE: audit_logs
-- Stores all system actions for auditing
-- ============================================
CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    action VARCHAR(100) NOT NULL,
    details TEXT,
    ip_address VARCHAR(45),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_audit_logs_created_at ON audit_logs(created_at);