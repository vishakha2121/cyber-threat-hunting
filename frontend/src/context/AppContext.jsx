import React, { createContext, useState, useContext } from 'react';

const AppContext = createContext();

export const useAppContext = () => useContext(AppContext);

export const AppProvider = ({ children }) => {
  const [theme, setTheme] = useState('dark');
  const [notifications, setNotifications] = useState([]);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);

  const addNotification = (notification) => {
    setNotifications([...notifications, { ...notification, id: Date.now() }]);
    setTimeout(() => {
      setNotifications(prev => prev.filter(n => n.id !== notification.id));
    }, 5000);
  };

  const value = {
    theme,
    setTheme,
    notifications,
    addNotification,
    sidebarCollapsed,
    setSidebarCollapsed
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};