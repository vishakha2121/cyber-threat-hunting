import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { FaCheckCircle, FaPlay } from 'react-icons/fa';
import toast from 'react-hot-toast';

const ResponseRecommender = () => {
  const [recommendations, setRecommendations] = useState([]);  // Initialize as empty array
  const [executing, setExecuting] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchRecommendations = async () => {
    setLoading(true);
    try {
      const response = await axios.get('http://localhost:8000/api/agents/recommendations');
      if (response.data && response.data.recommendations) {
        setRecommendations(response.data.recommendations);
      } else {
        // Mock data
        setRecommendations([
          {
            id: 1,
            threat_name: 'SQL Injection Attack',
            recommendation: 'Implement parameterized queries immediately',
            priority: 'critical',
            steps: ['Identify vulnerable endpoints', 'Apply WAF rules', 'Implement input sanitization'],
            confidence: 95,
            estimated_time: '2-4 hours'
          },
          {
            id: 2,
            threat_name: 'Malware Detection',
            recommendation: 'Isolate affected systems and run antivirus scan',
            priority: 'high',
            steps: ['Disconnect from network', 'Run full scan', 'Check persistence'],
            confidence: 92,
            estimated_time: '1-2 hours'
          }
        ]);
      }
    } catch (error) {
      console.error('Error fetching recommendations:', error);
      toast.error('Failed to fetch recommendations');
    } finally {
      setLoading(false);
    }
  };

  const executeAction = async (actionId) => {
    setExecuting(actionId);
    try {
      await axios.post(`http://localhost:8000/api/agents/execute/${actionId}`);
      toast.success('Response action executed successfully');
      fetchRecommendations();
    } catch (error) {
      toast.error('Failed to execute action');
    } finally {
      setExecuting(null);
    }
  };

  useEffect(() => {
    fetchRecommendations();
  }, []);

  if (!recommendations || !Array.isArray(recommendations)) {
    return (
      <div className="card">
        <h2>⚡ AI-Powered Response Recommendations</h2>
        <p>Loading recommendations...</p>
      </div>
    );
  }

  return (
    <div className="card">
      <h2>⚡ AI-Powered Response Recommendations</h2>
      <p style={{ marginTop: '10px', color: '#00ff88' }}>Powered by Gemini AI</p>

      {loading && <p>Loading recommendations...</p>}

      <div style={{ marginTop: '20px' }}>
        {recommendations.length === 0 ? (
          <p>No recommendations available. Run agents to generate recommendations.</p>
        ) : (
          recommendations.map((rec, idx) => (
            <div key={idx} style={{
              padding: '20px',
              margin: '15px 0',
              background: 'rgba(255, 255, 255, 0.05)',
              borderRadius: '10px',
              borderLeft: `4px solid ${rec.priority === 'critical' ? '#ff3366' : rec.priority === 'high' ? '#ffaa00' : '#00ff88'}`
            }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <h3 style={{ color: '#ffaa00' }}>{rec.threat_name || 'Unknown Threat'}</h3>
                <button 
                  onClick={() => executeAction(rec.id)}
                  className="btn-primary"
                  disabled={executing === rec.id}
                >
                  {executing === rec.id ? <FaPlay style={{ animation: 'spin 1s linear infinite' }} /> : <FaCheckCircle />}
                  {' '}{executing === rec.id ? 'Executing...' : 'Execute'}
                </button>
              </div>
              
              <p style={{ marginTop: '15px' }}>{rec.recommendation || 'No recommendation available'}</p>
              
              <div style={{ marginTop: '15px', padding: '10px', background: 'rgba(0, 255, 136, 0.1)', borderRadius: '5px' }}>
                <strong>📝 Steps to Mitigate:</strong>
                <ol style={{ marginTop: '10px', marginLeft: '20px' }}>
                  {(rec.steps || ['Step 1', 'Step 2', 'Step 3']).map((step, i) => (
                    <li key={i} style={{ margin: '5px 0' }}>{step}</li>
                  ))}
                </ol>
              </div>
              
              <div style={{ marginTop: '10px', fontSize: '12px' }}>
                <span>🤖 Confidence Score: {rec.confidence || 90}%</span>
                <span style={{ marginLeft: '20px' }}>⏱️ Estimated Time: {rec.estimated_time || 'N/A'}</span>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default ResponseRecommender;