import React from 'react';
import { useNavigate } from 'react-router-dom';
import { FaShieldAlt, FaRobot, FaChartLine, FaLock } from 'react-icons/fa';

const Home = () => {
  const navigate = useNavigate();

  const features = [
    { icon: <FaRobot size={40} />, title: 'AI-Powered Agents', desc: '4 autonomous agents working 24/7' },
    { icon: <FaChartLine size={40} />, title: 'Real-time Monitoring', desc: 'Live threat detection and alerts' },
    { icon: <FaLock size={40} />, title: 'Advanced Security', desc: 'Enterprise-grade protection' },
    { icon: <FaShieldAlt size={40} />, title: 'Automated Response', desc: 'Instant threat mitigation' }
  ];

  return (
    <div style={{ padding: '40px' }}>
      <div style={{ textAlign: 'center', marginBottom: '60px' }}>
        <h1 style={{ fontSize: '48px', background: 'linear-gradient(135deg, #00ff88, #00ccff)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
          Autonomous Cybersecurity Threat Hunting
        </h1>
        <p style={{ fontSize: '20px', marginTop: '20px', color: '#aaa' }}>
          Next-gen AI-powered security platform with intelligent threat hunting agents
        </p>
        <button onClick={() => navigate('/dashboard')} className="btn-primary" style={{ marginTop: '30px', fontSize: '18px', padding: '12px 30px' }}>
          Launch Platform →
        </button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '30px', marginTop: '40px' }}>
        {features.map((feature, idx) => (
          <div key={idx} className="card" style={{ textAlign: 'center' }}>
            <div style={{ color: '#00ff88', marginBottom: '20px' }}>{feature.icon}</div>
            <h3>{feature.title}</h3>
            <p style={{ marginTop: '10px', color: '#aaa' }}>{feature.desc}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Home;