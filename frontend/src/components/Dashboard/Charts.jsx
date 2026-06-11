import React from 'react';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const Charts = ({ threatTypes, severityData }) => {
  const defaultThreats = [
    { name: 'Malware', value: 35 },
    { name: 'Phishing', value: 28 },
    { name: 'DDoS', value: 20 },
    { name: 'Ransomware', value: 17 }
  ];

  const defaultSeverity = [
    { level: 'Critical', count: 12 },
    { level: 'High', count: 28 },
    { level: 'Medium', count: 35 },
    { level: 'Low', count: 25 }
  ];

  const COLORS = ['#ff3366', '#ffaa00', '#00ccff', '#00ff88'];

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
      <div className="card">
        <h3>Threat Types Distribution</h3>
        <ResponsiveContainer width="100%" height={300}>
          <PieChart>
            <Pie data={threatTypes || defaultThreats} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={100} label>
              {(threatTypes || defaultThreats).map((entry, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </ResponsiveContainer>
      </div>

      <div className="card">
        <h3>Threat Severity Levels</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={severityData || defaultSeverity}>
            <XAxis dataKey="level" stroke="#e0e0e0" />
            <YAxis stroke="#e0e0e0" />
            <Tooltip />
            <Bar dataKey="count" fill="#00ff88" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default Charts;