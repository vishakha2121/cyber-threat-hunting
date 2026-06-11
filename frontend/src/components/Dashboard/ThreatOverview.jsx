import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const ThreatOverview = ({ data }) => {
  const threatData = data || [
    { time: '00:00', threats: 4, blocked: 3 },
    { time: '04:00', threats: 7, blocked: 6 },
    { time: '08:00', threats: 12, blocked: 10 },
    { time: '12:00', threats: 15, blocked: 13 },
    { time: '16:00', threats: 9, blocked: 8 },
    { time: '20:00', threats: 6, blocked: 5 }
  ];

  return (
    <div className="card">
      <h3>📊 Threat Overview (Last 24 Hours)</h3>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={threatData}>
          <CartesianGrid strokeDasharray="3 3" stroke="#2a2f4a" />
          <XAxis dataKey="time" stroke="#e0e0e0" />
          <YAxis stroke="#e0e0e0" />
          <Tooltip contentStyle={{ background: '#1a1f3a', border: '1px solid #00ff88' }} />
          <Line type="monotone" dataKey="threats" stroke="#ff3366" strokeWidth={2} />
          <Line type="monotone" dataKey="blocked" stroke="#00ff88" strokeWidth={2} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default ThreatOverview;