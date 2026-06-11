import React, { useState, useEffect } from 'react';
import axios from 'axios';
import ThreatOverview from '../components/Dashboard/ThreatOverview';
import AgentStatusCard from '../components/Dashboard/AgentStatusCard';
import Charts from '../components/Dashboard/Charts';

const Dashboard = () => {
  const [stats, setStats] = useState({
    totalThreats: 0,
    blockedAttacks: 0,
    activeAgents: 0,
    responseTime: 0
  });

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await axios.get('/api/dashboard/stats');
        setStats(response.data);
      } catch (error) {
        console.error('Error fetching stats:', error);
      }
    };
    fetchStats();
  }, []);

  const statCards = [
    { title: 'Total Threats Detected', value: stats.totalThreats || 1247, change: '+12%', color: '#ff3366' },
    { title: 'Blocked Attacks', value: stats.blockedAttacks || 1156, change: '+8%', color: '#00ff88' },
    { title: 'Active Agents', value: stats.activeAgents || 4, change: '0%', color: '#00ccff' },
    { title: 'Avg Response Time', value: `${stats.responseTime || 2.4}s`, change: '-0.3s', color: '#ffaa00' }
  ];

  return (
    <div>
      <h1 style={{ marginBottom: '30px' }}>Security Dashboard</h1>
      
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '20px', marginBottom: '30px' }}>
        {statCards.map((stat, idx) => (
          <div key={idx} className="card">
            <h4>{stat.title}</h4>
            <div style={{ fontSize: '32px', fontWeight: 'bold', marginTop: '10px', color: stat.color }}>
              {stat.value}
            </div>
            <div style={{ marginTop: '10px', fontSize: '12px', color: stat.change.startsWith('+') ? '#00ff88' : '#ff3366' }}>
              {stat.change} from last hour
            </div>
          </div>
        ))}
      </div>

      <ThreatOverview />
      <div style={{ marginTop: '30px' }}>
        <h3>Agent Status</h3>
        <AgentStatusCard />
      </div>
      <div style={{ marginTop: '30px' }}>
        <Charts />
      </div>
    </div>
  );
};

export default Dashboard;