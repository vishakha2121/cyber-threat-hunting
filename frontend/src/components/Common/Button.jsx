import React from 'react';

const Button = ({ children, onClick, type = 'primary', disabled = false, style = {} }) => {
  const buttonStyles = {
    primary: {
      background: 'linear-gradient(135deg, #00ff88, #00cc66)',
      color: '#0a0e27'
    },
    secondary: {
      background: 'rgba(255, 255, 255, 0.1)',
      color: '#e0e0e0',
      border: '1px solid #00ff88'
    },
    danger: {
      background: '#ff3366',
      color: '#fff'
    }
  };

  return (
    <button
      onClick={onClick}
      disabled={disabled}
      style={{
        padding: '10px 20px',
        border: 'none',
        borderRadius: '8px',
        cursor: disabled ? 'not-allowed' : 'pointer',
        opacity: disabled ? 0.5 : 1,
        transition: 'all 0.3s ease',
        ...buttonStyles[type],
        ...style
      }}
    >
      {children}
    </button>
  );
};

export default Button;