# ❄️ PolarGrid AI — Polar Command Centre

<div align="center">

  <p><strong>AI-Driven Smart Energy Management System for Polar Research Stations</strong></p>
  <p><em>Smart India Hackathon 2026 | Problem Statement ID: 26061 | Theme: Clean & Green Technology</em></p>

  <p>
    <a href="https://polar-commandcentre.vercel.app/" target="_blank">🌐 Live Production App</a> •
    <a href="https://polar-station-energy-system.onrender.com" target="_blank">⚡ Live Backend API</a> •
    <a href="#-system-architecture">🏗️ Architecture</a> •
    <a href="#-key-features">✨ Features</a> •
    <a href="#%EF%B8%8F-tech-stack">🛠️ Tech Stack</a>
  </p>

</div>

---

##  Executive Summary

India operates three polar research bases—**Bharati** and **Maitri** in Antarctica, and **Himadri** in the Arctic—with **Maitri II** targeted for 2032 as a zero-diesel, fully renewable station[cite: 1]. Extreme polar environments present critical survival challenges: once-a-year fuel resupply windows, weeks of continuous darkness (polar night) with zero solar generation, severe satellite bandwidth limits, and complete absence of an external utility grid[cite: 1].

**PolarGrid AI** replaces manual generator logs with an integrated microgrid management layer delivering predictive zone-level load forecasting, polar-night-aware renewable scheduling, probabilistic fuel-runway modeling, and safety-tiered load shedding[cite: 1].

---

##  System Architecture

<div align="center">
  <img width="765" height="1024" alt="unnamed" src="https://github.com/user-attachments/assets/d30b9410-d2ac-480a-9062-ddbf5c6ac3ca" />

  <p><em>Figure 1: End-to-end data flow from calibrated synthetic generation to the live dashboard.</em></p>
</div>

---

##  Key Features

### 1. AI Forecasting & Energy Intelligence
* **Zone-Wise Load Forecasting:** Predicts next-24-hour power demand across individual zones (Heating, Labs, Kitchen, Dorms) with a 90% confidence interval using Prophet[cite: 1].
* **Fuel-Runway Confidence Forecast:** Projects remaining days of fuel as a statistical probability range (e.g., 222–302 days) rather than an arbitrary single point[cite: 1].
* **Polar-Night Astronomical Solar Modeling:** Integrates the `astral` engine to calculate station-specific solar geometry, accurately modeling complete winter sunlight blackouts[cite: 1].
* **Shiftable Load Optimization:** Identifies flexible discretionary demands (such as kitchen water heating) and shifts them to solar/wind surplus windows[cite: 1].

### 2. Operational Safety & Grid Resilience
* **Renewable-First Dispatch Engine:** Dynamically orchestrates energy distribution across available sources (Renewables ➔ Battery Bank ➔ Diesel/Jet-A1 Gensets)[cite: 1].
* **Safety-Tiered Load Shedding:** Categorizes loads into `Critical`, `Important`, and `Low Priority`[cite: 1]. Automatically sheds only low-priority circuits; critical heating and medical gear are never auto-shed[cite: 1].
* **Predictive Mechanical Health Monitoring:** Uses Isolation Forest anomaly detection on temperature and vibration data to surface generator/bearing faults weeks before breakdown[cite: 1].
* **Battery Storage Simulation:** Simulates charge and discharge curves for proposed battery storage additions to assess renewable smoothing[cite: 1].

### 3. Command & HQ Oversight
* **NCPOR HQ Fleet Command View:** Unified modal displaying aggregated metrics across all stations (combined personnel, reserve fuel, total load, and health)[cite: 1].
* **Sat-Link 850B Compressed Telemetry:** Simulates low-bandwidth satellite links (e.g., Iridium SBD) by bundling state into small periodic payloads[cite: 1].
* **Interactive Scenario Simulator:** Stress-tests stations against operational crises, such as resupply ship delays, sudden storm weeks, or personnel surges[cite: 1].
* **AI Station Copilot:** Telemetry-grounded natural language assistant querying live database state to answer operational queries directly[cite: 1].
* **Sustainability Audit Generator:** Continuously quantifies fuel saved and CO₂ avoided against baseline, exportable to audit-ready reports[cite: 1].

---

##  Tech Stack

| Domain | Technology | Justification |
|---|---|---|
| **Frontend UI** | React, TypeScript, TanStack Start | Type-safe, high-performance UI state synchronization[cite: 1] |
| **Styling & Components** | Tailwind CSS, shadcn/ui, Lucide Icons | Accessible, theme-consistent component design[cite: 1] |
| **Data Visualization** | Recharts | Declarative charting for load, fuel, and renewable curves[cite: 1] |
| **Backend Framework** | Python, FastAPI, Uvicorn | Async REST endpoints with native validation[cite: 1] |
| **Machine Learning** | Meta Prophet, scikit-learn | Time-series forecasting and unsupervised anomaly detection[cite: 1] |
| **Astronomical Math** | astral | Exact astronomical daylight and solar coordinate computations[cite: 1] |
| **Database** | SQLite3 | Zero-configuration SQL persistence suited for station caching[cite: 1] |
| **Deployment** | Vercel (Frontend), Render (Backend) | Edge hosting and persistent web services[cite: 1] |

---

##  Station Calibration & Ground Truth

Operational models are calibrated against 12 years of **NCPOR / NCAOR Annual Reports (2013–2025)** and **National Polar Data Center (NPDC)** datasets[cite: 1]:

| Station | Location | Specifications & Real Calibration | Infrastructure Type |
|---|---|---|---|
| **Bharati** | 69°24′S, 76°11′E | 3×100 kVA CHP Gensets, 300,000 L Fuel Storage, ~726–745 L/day baseline[cite: 1] | Isolated Microgrid[cite: 1] |
| **Maitri** | 70°45′S, 11°44′E | ~320 KL Stated Annual Requirement, ~349,000–387,000 L/yr baseline[cite: 1] | Isolated Microgrid[cite: 1] |
| **Himadri** | 78°55′N, 11°56′E | Commissioned 2008 in Ny-Ålesund, Arctic[cite: 1] | Shared International Grid[cite: 1] |

* **Fuel-to-Power Constant:** 0.238 L of Jet-A1 / diesel per kWh generated (*Tin et al.*)[cite: 1].
* **Emissions Factor:** 2.68 kg CO₂ per liter of fuel[cite: 1].

---

##  Local Setup Guide

### 1. Clone the Repository
```bash
git clone [https://github.com/Rudra-25-12/Polar-Command-Centre.git](https://github.com/Rudra-25-12/Polar-Command-Centre.git)
cd Polar-Command-Centre
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run synthetic data generation scripts
python generate_data.py
python generate_battery.py
python generate_equipment_data.py

# Start FastAPI server
uvicorn main:app --reload --port 8000
```

### 3. Frontend Setup
```bash
cd ../frontend
npm install
npm run dev
```

---

##  Problem Statement Details

* **Event:** Smart India Hackathon 2026
* **Problem Statement ID:** 26061
* **Title:** AI-Driven Smart Energy Management System for Polar Research Stations
* **Ministry / Department:** Ministry of Earth Sciences (MoES) / National Centre for Polar and Ocean Research (NCPOR)
* **Theme:** Clean & Green Technology

---

##  License

This project is licensed under the [MIT License](LICENSE).
