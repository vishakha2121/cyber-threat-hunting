import React, { useState } from 'react';
import LogMonitor from '../components/Agents/LogMonitor';
import ThreatIntel from '../components/Agents/ThreatIntel';
import VulnerabilityMapper from '../components/Agents/VulnerabilityMapper';
import ResponseRecommender from '../components/Agents/ResponseRecommender';

const ThreatHunt = () => {
  const [activeTab, setActiveTab] = useState('logs');

  const tabs = [
    { id: 'logs', name: '📋 Log Monitor', component: <LogMonitor /> },
    { id: 'intel', name: '🌍 Threat Intel', component: <ThreatIntel /> },
    { id: 'vuln', name: '🔍 Vulnerability Mapper', component: <VulnerabilityMapper /> },
    { id: 'response', name: '⚡ Response Recommender', component: <ResponseRecommender /> }
  ];

  return (
    <div>
      <h1 style={{ marginBottom: '30px' }}>Active Threat Hunting</h1>
      
      <div style={{ display: 'flex', gap: '10px', marginBottom: '30px', borderBottom: '1px solid rgba(0,255,136,0.2)', paddingBottom: '10px' }}>
        {tabs.map(tab => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            style={{
              padding: '10px 20px',
              background: activeTab === tab.id ? 'rgba(0, 255, 136, 0.2)' : 'transparent',
              border: activeTab === tab.id ? '1px solid #00ff88' : '1px solid transparent',
              borderRadius: '8px',
              cursor: 'pointer',
              color: activeTab === tab.id ? '#00ff88' : '#e0e0e0'
            }}
          >
            {tab.name}
          </button>
        ))}
      </div>

      {tabs.find(tab => tab.id === activeTab)?.component}
    </div>
  );
};

export default ThreatHunt;