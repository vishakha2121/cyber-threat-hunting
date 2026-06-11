-- ============================================
-- ThreatHunt AI - Sample Data for Testing
-- ============================================

-- ============================================
-- Insert Sample Users
-- ============================================
INSERT INTO users (username, email, hashed_password, role) VALUES
('admin', 'admin@threathunt.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.VTtY8T2UvWqHOK', 'admin'),
('security_analyst', 'analyst@threathunt.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.VTtY8T2UvWqHOK', 'user');

-- ============================================
-- Insert Sample Threat Logs
-- ============================================
INSERT INTO threat_logs (source, message, severity, is_blocked, ip_address) VALUES
('firewall', 'Multiple failed login attempts from suspicious IP', 'high', 1, '192.168.1.100'),
('ids', 'SQL injection attempt detected in /login endpoint', 'critical', 1, '45.33.22.11'),
('webserver', 'Suspicious GET request with encoded payload', 'medium', 0, '103.45.67.89'),
('database', 'Unusual query pattern - possible data exfiltration', 'high', 1, '192.168.1.50'),
('firewall', 'Port scanning detected from external IP', 'medium', 1, '185.130.5.253'),
('ids', 'Known malware signature matched: Emotet', 'critical', 1, '94.23.15.66'),
('application', 'Failed authentication 50 times in 5 minutes', 'high', 1, '45.33.22.11'),
('webserver', 'XSS attack pattern detected in user input', 'medium', 0, '103.45.67.89'),
('database', 'Privilege escalation attempt detected', 'critical', 1, '192.168.1.200'),
('firewall', 'Unusual outbound connection to known C2 server', 'high', 1, '192.168.1.75');

-- ============================================
-- Insert Sample Vulnerabilities (CVEs)
-- ============================================
INSERT INTO vulnerabilities (cve_id, description, cvss_score, severity, affected_systems, remediation, status) VALUES
('CVE-2024-12345', 'Remote Code Execution in Apache Log4j2', 9.8, 'critical', 'Apache Log4j2 versions 2.0-beta9 to 2.17.0', 'Update to Log4j 2.17.1 or later', 'open'),
('CVE-2024-67890', 'SQL Injection in popular CMS', 8.5, 'high', 'Content Management System v1.0-2.0', 'Apply security patch or upgrade to v2.1', 'in_progress'),
('CVE-2024-54321', 'Cross-Site Scripting in Web Framework', 6.5, 'medium', 'Web Framework versions 3.x to 4.x', 'Implement input sanitization and CSP headers', 'open'),
('CVE-2024-11111', 'Privilege Escalation in Linux Kernel', 7.8, 'high', 'Linux Kernel 5.4 - 5.15', 'Update kernel to version 5.15.25 or later', 'resolved'),
('CVE-2024-22222', 'Authentication Bypass in API Gateway', 9.1, 'critical', 'API Gateway versions 2.x', 'Apply hotfix or upgrade to version 3.0', 'open'),
('CVE-2024-33333', 'Information Disclosure via Error Messages', 5.3, 'medium', 'Multiple applications', 'Disable detailed error messages in production', 'in_progress');

-- ============================================
-- Insert Sample Recommendations
-- ============================================
INSERT INTO recommendations (threat_name, recommendation, priority, steps, confidence, estimated_time, status) VALUES
('SQL Injection Attack', 'Immediately implement parameterized queries and input validation', 'critical', 
'["Identify all vulnerable endpoints", "Apply Web Application Firewall rules", "Implement input sanitization", "Run security scan to verify fix"]', 
95, '2-4 hours', 'pending'),

('Malware Detection - Emotet', 'Isolate affected systems and run full antivirus scan', 'high',
'["Disconnect affected systems from network", "Run full malware scan", "Check for persistence mechanisms", "Apply latest security patches"]',
92, '1-2 hours', 'pending'),

('Brute Force Attack', 'Enable rate limiting and account lockout policies', 'medium',
'["Configure fail2ban or similar tool", "Implement CAPTCHA after 3 failed attempts", "Enable MFA for all users", "Monitor for continued attacks"]',
88, '30 minutes', 'executed'),

('CVE-2024-12345 - Log4j', 'Emergency patch required for Log4j vulnerability', 'critical',
'["Identify all systems running Log4j", "Apply emergency patch or upgrade", "Restart affected services", "Monitor for exploitation attempts"]',
98, '1 hour', 'pending');

-- ============================================
-- Insert Sample Agent Status
-- ============================================
INSERT INTO agent_status (agent_name, status, last_scan, threats_found, last_message) VALUES
('Log Monitor Agent', 'active', datetime('now'), 23, 'Monitoring logs - 127 events processed'),
('Threat Intelligence Agent', 'active', datetime('now'), 45, 'Threat feed updated - 3 new IOCs'),
('Vulnerability Mapper Agent', 'warning', datetime('now'), 12, 'Scan completed - 6 vulnerabilities found'),
('Response Recommendation Agent', 'active', datetime('now'), 8, 'Generated 4 new recommendations');

-- ============================================
-- Insert Sample Alerts
-- ============================================
INSERT INTO alerts (title, description, severity, source, status) VALUES
('Critical: SQL Injection Attack Detected', 'Multiple SQL injection attempts detected from IP 45.33.22.11', 'critical', 'IDS', 'active'),
('Warning: Failed Login Attempts', 'Over 100 failed login attempts in past hour', 'warning', 'Firewall', 'active'),
('Info: Agent Status Change', 'Vulnerability Mapper Agent entered warning state', 'info', 'Scheduler', 'acknowledged'),
('Critical: Log4j Vulnerability Detected', 'Systems running vulnerable Log4j version found', 'critical', 'Scanner', 'active');

-- ============================================
-- Insert Sample Audit Logs
-- ============================================
INSERT INTO audit_logs (user_id, action, details, ip_address) VALUES
(1, 'LOGIN', 'Admin user logged in', '127.0.0.1'),
(1, 'AGENT_TRIGGER', 'Manually triggered all agents', '127.0.0.1'),
(2, 'REPORT_GENERATED', 'Generated weekly security report', '192.168.1.100');

-- ============================================
-- Create Views for Reporting
-- ============================================

-- View: Threat Summary by Severity
CREATE VIEW IF NOT EXISTS v_threat_summary AS
SELECT 
    severity,
    COUNT(*) as count,
    SUM(CASE WHEN is_blocked = 1 THEN 1 ELSE 0 END) as blocked_count,
    ROUND(100.0 * SUM(CASE WHEN is_blocked = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as block_rate
FROM threat_logs
GROUP BY severity;

-- View: Daily Threat Trend
CREATE VIEW IF NOT EXISTS v_daily_trend AS
SELECT 
    DATE(timestamp) as date,
    COUNT(*) as total_threats,
    SUM(CASE WHEN severity = 'critical' THEN 1 ELSE 0 END) as critical_count,
    SUM(CASE WHEN severity = 'high' THEN 1 ELSE 0 END) as high_count
FROM threat_logs
WHERE timestamp >= datetime('now', '-7 days')
GROUP BY DATE(timestamp)
ORDER BY date DESC;

-- View: Open Vulnerabilities
CREATE VIEW IF NOT EXISTS v_open_vulnerabilities AS
SELECT 
    severity,
    COUNT(*) as count,
    ROUND(AVG(cvss_score), 1) as avg_cvss
FROM vulnerabilities
WHERE status IN ('open', 'in_progress')
GROUP BY severity;

-- ============================================
-- Create Triggers for Automation
-- ============================================

-- Trigger: Auto-update agent status timestamp
CREATE TRIGGER IF NOT EXISTS update_agent_status_timestamp 
AFTER UPDATE ON agent_status
BEGIN
    UPDATE agent_status SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger: Log vulnerability status changes
CREATE TRIGGER IF NOT EXISTS log_vulnerability_status_change
AFTER UPDATE OF status ON vulnerabilities
BEGIN
    INSERT INTO audit_logs (action, details) 
    VALUES ('VULNERABILITY_STATUS_CHANGE', 
            'CVE ' || OLD.cve_id || ' status changed from ' || OLD.status || ' to ' || NEW.status);
END;