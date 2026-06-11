import React, { useState } from 'react';
import { FaShieldAlt, FaBell, FaUserCircle, FaSearch } from 'react-icons/fa';

const Header = () => {
  const [searchTerm, setSearchTerm] = useState('');

  return (
    <header style={{
      position: 'fixed',
      top: 0,
      right: 0,
      left: 250,
      height: '60px',
      background: 'rgba(10, 14, 39, 0.95)',
      backdropFilter: 'blur(10px)',
      borderBottom: '1px solid rgba(0, 255, 136, 0.2)',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'space-between',
      padding: '0 30px',
      zIndex: 1000
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '20px', flex: 1 }}>
        <div style={{ position: 'relative', width: '300px' }}>
          <FaSearch style={{ position: 'absolute', left: '10px', top: '50%', transform: 'translateY(-50%)', color: '#00ff88' }} />
          <input
            type="text"
            placeholder="Search threats, logs, vulnerabilities..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            style={{
              width: '100%',
              padding: '8px 15px 8px 35px',
              background: 'rgba(255, 255, 255, 0.05)',
              border: '1px solid rgba(0, 255, 136, 0.3)',
              borderRadius: '8px',
              color: '#fff'
            }}
          />
        </div>
      </div>
      
      <div style={{ display: 'flex', gap: '20px', alignItems: 'center' }}>
        <FaBell style={{ fontSize: '20px', cursor: 'pointer', color: '#00ff88' }} />
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
          <FaUserCircle style={{ fontSize: '24px' }} />
          <span>Security Admin</span>
        </div>
      </div>
    </header>
  );
};

export default Header;