import React, { useEffect } from 'react';
import { FaTimes, FaInfoCircle, FaCheckCircle, FaExclamationTriangle } from 'react-icons/fa';

const Alert = ({ type = 'info', message, onClose, duration = 5000 }) => {
  useEffect(() => {
    if (duration && onClose) {
      const timer = setTimeout(onClose, duration);
      return () => clearTimeout(timer);
    }
  }, [duration, onClose]);

  const icons = {
    success: <FaCheckCircle />,
    error: <FaExclamationTriangle />,
    warning: <FaExclamationTriangle />,
    info: <FaInfoCircle />
  };

  const colors = {
    success: '#00ff88',
    error: '#ff3366',
    warning: '#ffaa00',
    info: '#00ccff'
  };

  return (
    <div style={{
      position: 'fixed',
      top: '80px',
      right: '20px',
      background: `linear-gradient(135deg, ${colors[type]}20, ${colors[type]}10)`,
      borderLeft: `4px solid ${colors[type]}`,
      padding: '15px 20px',
      borderRadius: '8px',
      display: 'flex',
      alignItems: 'center',
      gap: '10px',
      backdropFilter: 'blur(10px)',
      zIndex: 9999,
      animation: 'slideIn 0.3s ease'
    }}>
      <span style={{ color: colors[type] }}>{icons[type]}</span>
      <span>{message}</span>
      {onClose && <FaTimes onClick={onClose} style={{ cursor: 'pointer', marginLeft: '10px' }} />}
    </div>
  );
};

export default Alert;