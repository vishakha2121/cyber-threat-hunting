import React from 'react';
import { NavLink } from 'react-router-dom';
import { FaHome, FaTachometerAlt, FaShieldVirus, FaFileAlt, FaCog, FaRobot } from 'react-icons/fa';

const Sidebar = () => {
  const menuItems = [
    { path: '/', icon: <FaHome />, name: 'Home' },
    { path: '/dashboard', icon: <FaTachometerAlt />, name: 'Dashboard' },
    { path: '/threat-hunt', icon: <FaShieldVirus />, name: 'Threat Hunt' },
    { path: '/reports', icon: <FaFileAlt />, name: 'Reports' },
    { path: '/settings', icon: <FaCog />, name: 'Settings' }
  ];

  return (
    <div style={{
      position: 'fixed',
      left: 0,
      top: 0,
      width: '250px',
      height: '100vh',
      background: 'rgba(5, 8, 20, 0.95)',
      backdropFilter: 'blur(10px)',
      borderRight: '1px solid rgba(0, 255, 136, 0.2)',
      padding: '80px 0 20px 0'
    }}>
      <div style={{ textAlign: 'center', marginBottom: '30px' }}>
        <FaRobot style={{ fontSize: '40px', color: '#00ff88' }} />
        <h3 style={{ marginTop: '10px' }}>ThreatHunt AI</h3>
      </div>
      
      {menuItems.map((item) => (
        <NavLink
          key={item.path}
          to={item.path}
          style={({ isActive }) => ({
            display: 'flex',
            alignItems: 'center',
            gap: '15px',
            padding: '12px 25px',
            color: isActive ? '#00ff88' : '#e0e0e0',
            background: isActive ? 'rgba(0, 255, 136, 0.1)' : 'transparent',
            textDecoration: 'none',
            borderLeft: isActive ? '3px solid #00ff88' : '3px solid transparent',
            transition: 'all 0.3s ease'
          })}
        >
          {item.icon}
          <span>{item.name}</span>
        </NavLink>
      ))}
    </div>
  );
};

export default Sidebar;