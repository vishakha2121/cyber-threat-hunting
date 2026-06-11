-- ============================================
-- Migration 002: Add Agent Execution Logs
-- Version: 1.1
-- Date: 2024-01-15
-- ============================================

-- Create agent_execution_logs table
CREATE TABLE IF NOT EXISTS agent_execution_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_name VARCHAR(100) NOT NULL,
    execution_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    duration_seconds FLOAT,
    threats_found INTEGER DEFAULT 0,
    status VARCHAR(20) DEFAULT 'success',
    error_message TEXT,
    details JSON,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create index for faster queries
CREATE INDEX idx_agent_logs_agent ON agent_execution_logs(agent_name);
CREATE INDEX idx_agent_logs_time ON agent_execution_logs(execution_time);

-- Add new columns to recommendations table
ALTER TABLE recommendations ADD COLUMN executed_by VARCHAR(100);
ALTER TABLE recommendations ADD COLUMN execution_details JSON;

-- Add new columns to alerts table (if not exists)
ALTER TABLE alerts ADD COLUMN notification_sent BOOLEAN DEFAULT 0;
ALTER TABLE alerts ADD COLUMN notification_channel VARCHAR(50);

-- Create performance_metrics table
CREATE TABLE IF NOT EXISTS performance_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    metric_name VARCHAR(100) NOT NULL,
    metric_value FLOAT,
    unit VARCHAR(20),
    recorded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    tags JSON
);

CREATE INDEX idx_metrics_name ON performance_metrics(metric_name);
CREATE INDEX idx_metrics_time ON performance_metrics(recorded_at);

-- Insert sample performance metrics
INSERT INTO performance_metrics (metric_name, metric_value, unit, tags) VALUES
('avg_response_time', 2.4, 'seconds', '{"endpoint": "/api/threats"}'),
('agents_active', 4, 'count', '{"type": "hunting"}'),
('threats_per_minute', 15, 'count', '{"severity": "all"}');

-- Create a view for agent performance summary
CREATE VIEW IF NOT EXISTS v_agent_performance AS
SELECT 
    agent_name,
    COUNT(*) as total_executions,
    AVG(duration_seconds) as avg_duration,
    SUM(threats_found) as total_threats,
    ROUND(100.0 * SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END) / COUNT(*), 2) as success_rate
FROM agent_execution_logs
WHERE execution_time >= datetime('now', '-7 days')
GROUP BY agent_name;

-- Migration completed
SELECT 'Migration 002 completed successfully!' as status;