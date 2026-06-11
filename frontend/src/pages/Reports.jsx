import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { FaDownload, FaShare } from 'react-icons/fa';
import toast from 'react-hot-toast';

const Reports = () => {
  const [reports, setReports] = useState([]);
  const [dateRange, setDateRange] = useState('week');

  useEffect(() => {
    fetchReports();
  }, [dateRange]);

  const fetchReports = async () => {
    try {
      const response = await axios.get(`/api/reports?range=${dateRange}`);
      setReports(response.data.reports);
    } catch (error) {
      toast.error('Failed to fetch reports');
    }
  };

  const downloadReport = async (reportId) => {
    try {
      const response = await axios.get(`/api/reports/download/${reportId}`, { responseType: 'blob' });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `threat_report_${reportId}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      toast.success('Report downloaded');
    } catch (error) {
      toast.error('Download failed');
    }
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '30px' }}>
        <h1>Security Reports</h1>
        <div>
          <select value={dateRange} onChange={(e) => setDateRange(e.target.value)} className="btn-primary" style={{ marginRight: '10px' }}>
            <option value="day">Last 24 Hours</option>
            <option value="week">Last 7 Days</option>
            <option value="month">Last 30 Days</option>
          </select>
          <button className="btn-primary">Generate Report</button>
        </div>
      </div>

      <div>
        {reports.map((report, idx) => (
          <div key={idx} className="card" style={{ marginBottom: '20px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <h3>{report.title}</h3>
                <p style={{ color: '#aaa', marginTop: '5px' }}>Generated: {report.date}</p>
              </div>
              <div style={{ display: 'flex', gap: '10px' }}>
                <button onClick={() => downloadReport(report.id)} className="btn-primary">
                  <FaDownload /> Download
                </button>
                <button className="btn-primary">
                  <FaShare /> Share
                </button>
              </div>
            </div>
            <div style={{ marginTop: '15px' }}>
              <p>📊 Total Threats: {report.total_threats}</p>
              <p>🔴 Critical: {report.critical_count}</p>
              <p>✅ Resolved: {report.resolved_count}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Reports;