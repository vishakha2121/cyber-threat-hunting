import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { FaExternalLinkAlt } from 'react-icons/fa';

const ThreatIntel = () => {
  const [threats, setThreats] = useState([]);  // Initialize as empty array
  const [loading, setLoading] = useState(false);

  const fetchThreats = async () => {
    setLoading(true);
    try {
      const response = await axios.get('http://localhost:8000/api/agents/threat-intel');
      if (response.data && response.data.threats) {
        setThreats(response.data.threats);
      } else if (response.data && response.data.result && response.data.result.threats) {
        setThreats(response.data.result.threats);
      } else {
        // Mock data
        setThreats([
          { name: 'APT-42 Malware', severity: 'high', description: 'New malware variant targeting financial institutions', affected_systems: 'Windows Servers', first_seen: '2024-01-15', reference: '#' },
          { name: 'Log4j Exploit', severity: 'critical', description: 'Active exploitation of Log4j vulnerability', affected_systems: 'Java applications', first_seen: '2024-01-14', reference: '#' },
          { name: 'Ransomware Campaign', severity: 'high', description: 'New ransomware targeting SMBs', affected_systems: 'Windows & Linux', first_seen: '2024-01-13', reference: '#' },
        ]);
      }
    } catch (error) {
      console.error('Error fetching threats:', error);
      setThreats([
        { name: 'Demo Threat 1', severity: 'medium', description: 'This is mock data - Backend not connected', affected_systems: 'All', first_seen: new Date().toISOString(), reference: '#' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchThreats();
  }, []);

  if (!threats || !Array.isArray(threats)) {
    return (
      <div className="card">
        <h2>🌍 Threat Intelligence Feed</h2>
        <p>Loading threats...</p>
      </div>
    );
  }

  return (
    <div className="card">
      <h2>🌍 Threat Intelligence Feed</h2>
      {loading && <p>Loading threats...</p>}
      
      <div style={{ marginTop: '20px' }}>
        {threats.length === 0 ? (
          <p>No threats found.</p>
        ) : (
          threats.map((threat, idx) => (
            <div key={idx} style={{
              padding: '15px',
              margin: '10px 0',
              background: 'rgba(255, 255, 255, 0.05)',
              borderRadius: '8px'
            }}>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <h4 style={{ color: '#ff3366' }}>{threat.name || 'Unknown Threat'}</h4>
                <span className={`status-${threat.severity || 'medium'}`}>{(threat.severity || 'medium').toUpperCase()}</span>
              </div>
              <p style={{ marginTop: '10px' }}>{threat.description || 'No description available'}</p>
              <div style={{ marginTop: '10px', fontSize: '12px' }}>
                <span>🎯 Affected Systems: {threat.affected_systems || 'Unknown'}</span>
                <span style={{ marginLeft: '20px' }}>📅 First Seen: {threat.first_seen || 'N/A'}</span>
              </div>
              <a href={threat.reference || '#'} target="_blank" rel="noopener noreferrer" style={{ color: '#00ff88', marginTop: '10px', display: 'inline-block' }}>
                Read More <FaExternalLinkAlt style={{ fontSize: '10px' }} />
              </a>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default ThreatIntel;