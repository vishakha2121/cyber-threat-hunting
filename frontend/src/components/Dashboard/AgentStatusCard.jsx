import React from 'react';
import { FaCheckCircle, FaExclamationTriangle, FaSpinner } from 'react-icons/fa';

const AgentStatusCard = ({ agents }) => {
  const defaultAgents = [
    { name: 'Log Monitor', status: 'active', lastScan: '2s ago', threats: 23 },
    { name: 'Threat Intelligence', status: 'active', lastScan: '5s ago', threats: 45 },
    { name: 'Vulnerability Mapper', status: 'warning', lastScan: '10s ago', threats: 12 },
    { name: 'Response Recommender', status: 'active', lastScan: '3s ago', threats: 8 }
  ];

  const agentList = agents || defaultAgents;

  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '20px' }}>
      {agentList.map((agent, idx) => (
        <div key={idx} className="card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <h4>{agent.name}</h4>
            {agent.status === 'active' && <FaCheckCircle style={{ color: '#00ff88' }} />}
            {agent.status === 'warning' && <FaExclamationTriangle style={{ color: '#ffaa00' }} />}
            {agent.status === 'loading' && <FaSpinner style={{ color: '#00ccff', animation: 'spin 1s linear infinite' }} />}
          </div>
          <div style={{ marginTop: '10px' }}>
            <p>📡 Last Scan: {agent.lastScan}</p>
            <p>⚠️ Threats Found: {agent.threats}</p>
          </div>
        </div>
      ))}
    </div>
  );
};

export default AgentStatusCard;