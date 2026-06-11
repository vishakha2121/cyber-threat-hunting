# 🦅 ThreatHunt AI - Autonomous Cybersecurity Threat Hunting Platform

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![React](https://img.shields.io/badge/React-18-blue.svg)](https://reactjs.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com)
[![SQLite](https://img.shields.io/badge/SQLite-3.41-blue.svg)](https://sqlite.org)
[![Gemini AI](https://img.shields.io/badge/Gemini-AI-orange.svg)](https://deepmind.google/technologies/gemini/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Table of Contents

1. [Overview](#-overview)
2. [Key Features](#-key-features)
3. [System Architecture](#-system-architecture)
4. [Technology Stack](#-technology-stack)
5. [Project Structure](#-project-structure)
6. [Quick Start Guide](#-quick-start-guide)
7. [Detailed Setup Instructions](#-detailed-setup-instructions)
8. [How to Use](#-how-to-use)
9. [API Endpoints](#-api-endpoints)
10. [Testing with Fake Data](#-testing-with-fake-data)
11. [Troubleshooting](#-troubleshooting)
12. [Performance Optimization](#-performance-optimization)
13. [Interview Preparation](#-interview-preparation)
14. [Screenshots & Demo](#-screenshots--demo)
15. [FAQ](#-faq)
16. [Contributing](#-contributing)
17. [License](#-license)

---

## 🎯 Overview

**ThreatHunt AI** is an autonomous cybersecurity threat hunting platform that simulates a real-world Security Operations Center (SOC). It uses **4 intelligent AI agents** that work together to detect, analyze, and respond to security threats in real-time.

### Why This Project?

- 🎓 **Perfect for interviews** - Demonstrates full-stack + AI + security
- 💻 **CPU-optimized** - Runs on any laptop (no GPU needed)
- 🤖 **Real AI integration** - Uses Google's Gemini API
- 🔐 **Enterprise-like features** - Multi-agent system, dashboard, reporting
- ⚡ **Production-ready code** - Clean architecture, modular design

### What Problem Does It Solve?

Organizations face thousands of security alerts daily. Manual analysis is impossible. ThreatHunt AI automates:
- Log monitoring and threat detection
- Threat intelligence gathering
- Vulnerability assessment
- Response recommendation generation

---

## ✨ Key Features

### 🤖 4 Autonomous Agents

| Agent | Function | Detection Methods |
|-------|----------|-------------------|
| **Log Monitor** | Scans system logs for threats | Signature-based, anomaly detection |
| **Threat Intelligence** | Gathers threat intelligence | IOC matching, reputation scoring |
| **Vulnerability Mapper** | Maps CVEs to assets | CVE database, risk calculation |
| **Response Recommender** | Generates AI responses | Gemini AI, playbook matching |

### 🎨 Frontend Features

- **Real-time Dashboard** - Live threat statistics and charts
- **Threat Hunting Interface** - Interactive agent controls
- **Report Generation** - Daily/weekly security reports
- **Settings Panel** - Configure agents and alerts
- **Responsive Design** - Works on desktop and tablet

### ⚙️ Backend Features

- **RESTful API** - FastAPI with automatic documentation
- **WebSocket Support** - Real-time threat updates
- **Background Scheduler** - Agents run automatically
- **SQLite Database** - Lightweight, no setup required
- **Gemini AI Integration** - Natural language threat analysis

---

## 🏗️ System Architecture

---

## 🛠️ Technology Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11+ | Core language |
| FastAPI | 0.104+ | Web framework |
| SQLAlchemy | 2.0+ | ORM for database |
| SQLite | 3.41+ | Database |
| Uvicorn | 0.24+ | ASGI server |
| google-generativeai | 0.3+ | Gemini AI integration |
| python-jose | 3.3+ | JWT authentication |
| schedule | 1.2+ | Agent scheduling |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| React | 18.2+ | UI framework |
| React Router | 6.20+ | Navigation |
| Axios | 1.6+ | HTTP client |
| Socket.IO | 4.5+ | WebSocket client |
| Chart.js | 4.4+ | Charts & graphs |
| Recharts | 2.10+ | Data visualization |
| React Hot Toast | 2.4+ | Notifications |

### DevOps & Tools
- **Git** - Version control
- **Docker** - Containerization (optional)
- **Postman** - API testing
- **VS Code** - Recommended IDE

---

## 📁 Project Structure
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env  # (Create .env file manually if no example)

# Initialize database
python -c "from app.database.db_connection import init_db; init_db()"

# Start backend server
python -m app.main
# Open new terminal window
cd frontend

# Install dependencies
npm install

# Start React app
npm start