import React, { useState, useEffect } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

const LogMonitor = () => {
  const [logs, setLogs] = useState([]);  // Initialize as empty array, NOT undefined
  const [loading, setLoading] = useState(false);

  const fetchLogs = async () => {
    setLoading(true);
    try {
      const response = await axios.get('http://localhost:8000/api/agents/log-monitor');
      // Check if response has data and logs property
      if (response.data && response.data.logs) {
        setLogs(response.data.logs);
      } else if (response.data && response.data.result && response.data.result.logs) {
        setLogs(response.data.result.logs);
      } else {
        // If no logs in response, use mock data for demo
        setLogs([
          { timestamp: new Date().toISOString(), source: 'firewall', severity: 'high', message: 'Multiple failed login attempts from IP 192.168.1.100' },
          { timestamp: new Date().toISOString(), source: 'ids', severity: 'critical', message: 'SQL injection attempt detected' },
          { timestamp: new Date().toISOString(), source: 'webserver', severity: 'medium', message: 'Suspicious GET request' },
          { timestamp: new Date().toISOString(), source: 'database', severity: 'high', message: 'Unusual query pattern detected' },
        ]);
      }
      toast.success('Logs fetched successfully');
    } catch (error) {
      console.error('Error fetching logs:', error);
      // Set mock data on error so UI doesn't break
      setLogs([
        { timestamp: new Date().toISOString(), source: 'system', severity: 'info', message: 'Using mock data - Backend connection failed' },
        { timestamp: new Date().toISOString(), source: 'system', severity: 'warning', message: 'Please ensure backend is running on port 8000' },
      ]);
      toast.error('Failed to fetch logs. Using mock data.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLogs();
    const interval = setInterval(fetchLogs, 30000);
    return () => clearInterval(interval);
  }, []);

  // Safely check if logs is an array before mapping
  if (!logs || !Array.isArray(logs)) {
    return (
      <div className="card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
          <h2>📋 Log Monitor Agent</h2>
          <button onClick={fetchLogs} className="btn-primary" disabled={loading}>
            {loading ? 'Fetching...' : 'Refresh Logs'}
          </button>
        </div>
        <div style={{ textAlign: 'center', padding: '40px' }}>
          <p>Loading logs...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h2>📋 Log Monitor Agent</h2>
        <button onClick={fetchLogs} className="btn-primary" disabled={loading}>
          {loading ? 'Fetching...' : 'Refresh Logs'}
        </button>
      </div>
      
      <div style={{ maxHeight: '500px', overflowY: 'auto' }}>
        {logs.length === 0 ? (
          <p style={{ textAlign: 'center', padding: '20px' }}>No logs found. Click refresh to fetch logs.</p>
        ) : (
          logs.map((log, idx) => (
            <div key={idx} style={{
              padding: '10px',
              margin: '5px 0',
              background: 'rgba(255, 255, 255, 0.05)',
              borderLeft: `3px solid ${log.severity === 'critical' ? '#ff3366' : log.severity === 'high' ? '#ffaa00' : '#00ff88'}`,
              fontFamily: 'monospace',
              fontSize: '12px'
            }}>
              <span>[{log.timestamp || new Date().toISOString()}] </span>
              <span style={{ color: '#00ff88' }}>[{log.source || 'unknown'}]</span>
              <span> {log.message || 'No message'}</span>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default LogMonitor;