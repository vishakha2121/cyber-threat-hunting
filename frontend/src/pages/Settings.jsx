import React, { useState } from 'react';
import toast from 'react-hot-toast';
import { FaSave } from 'react-icons/fa';

const Settings = () => {
  const [settings, setSettings] = useState({
    alertThreshold: 'high',
    autoResponse: true,
    notificationEmail: 'admin@threathunt.com',
    scanInterval: 30,
    geminiApiKey: 'your-api-key-here'
  });

  const handleChange = (key, value) => {
    setSettings({ ...settings, [key]: value });
  };

  const saveSettings = async () => {
    try {
      // await axios.post('/api/settings', settings);
      toast.success('Settings saved successfully');
    } catch (error) {
      toast.error('Failed to save settings');
    }
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '30px' }}>
        <h1>System Settings</h1>
        <button onClick={saveSettings} className="btn-primary">
          <FaSave /> Save Changes
        </button>
      </div>

      <div className="card">
        <h3>Alert Configuration</h3>
        <div style={{ marginTop: '20px' }}>
          <label>Alert Threshold:</label>
          <select
            value={settings.alertThreshold}
            onChange={(e) => handleChange('alertThreshold', e.target.value)}
            style={{ width: '100%', padding: '10px', marginTop: '5px', background: 'rgba(255,255,255,0.1)', border: '1px solid #00ff88', borderRadius: '5px', color: '#fff' }}
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="critical">Critical Only</option>
          </select>
        </div>

        <div style={{ marginTop: '20px' }}>
          <label>
            <input
              type="checkbox"
              checked={settings.autoResponse}
              onChange={(e) => handleChange('autoResponse', e.target.checked)}
              style={{ marginRight: '10px' }}
            />
            Enable Automated Response Actions
          </label>
        </div>

        <div style={{ marginTop: '20px' }}>
          <label>Notification Email:</label>
          <input
            type="email"
            value={settings.notificationEmail}
            onChange={(e) => handleChange('notificationEmail', e.target.value)}
            style={{ width: '100%', padding: '10px', marginTop: '5px', background: 'rgba(255,255,255,0.1)', border: '1px solid #00ff88', borderRadius: '5px', color: '#fff' }}
          />
        </div>

        <div style={{ marginTop: '20px' }}>
          <label>Agent Scan Interval (seconds):</label>
          <input
            type="number"
            value={settings.scanInterval}
            onChange={(e) => handleChange('scanInterval', parseInt(e.target.value))}
            style={{ width: '100%', padding: '10px', marginTop: '5px', background: 'rgba(255,255,255,0.1)', border: '1px solid #00ff88', borderRadius: '5px', color: '#fff' }}
          />
        </div>

        <div style={{ marginTop: '20px' }}>
          <label>Gemini API Key:</label>
          <input
            type="password"
            value={settings.geminiApiKey}
            onChange={(e) => handleChange('geminiApiKey', e.target.value)}
            style={{ width: '100%', padding: '10px', marginTop: '5px', background: 'rgba(255,255,255,0.1)', border: '1px solid #00ff88', borderRadius: '5px', color: '#fff' }}
          />
        </div>
      </div>
    </div>
  );
};

export default Settings;