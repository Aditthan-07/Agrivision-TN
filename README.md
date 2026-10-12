# AgriVision TN

**Smart Crop & Farmer Advisory System for Tamil Nadu**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-1.0.0-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14-black?logo=next.js&logoColor=white)](https://nextjs.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4+-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.16+-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](#license)

> A unified, AI-driven precision agriculture platform tailored for Tamil Nadu's agro-climatic zones, delivering localized crop yield forecasting, plant disease diagnostics, seasonal farm advisories, and welfare scheme navigation across all **38 districts**.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [API Reference](#-api-reference)
- [Districts Covered](#-districts-covered)
- [Troubleshooting](#-troubleshooting)

---

## Overview

**AgriVision TN** is an end-to-end intelligent agricultural decision support system designed specifically for the farming ecosystem of Tamil Nadu. By synthesizing regional soil profiles, meteorological patterns, and historical crop data with modern machine learning and computer vision architectures, AgriVision TN equips farmers and extension workers with actionable, data-backed insights.

The platform bridges complex machine learning models with an intuitive, accessible user interface to help maximize crop productivity, minimize crop loss through timely disease detection, and connect growers directly with vital government welfare initiatives.

---

## Key Features

- **Crop Yield Forecasting**  
  Employs ensemble regression models (Random Forest & Gradient Boosting, $R^2 \approx 0.97$) trained on Tamil Nadu agro-statistical data. Predicts crop output in metric tonnes and estimates market revenue (₹) factoring in district conditions, soil varieties, cultivation acreage, and seasonal rainfall.

- **Plant Leaf Disease Diagnosis**  
  Integrates a deep learning computer vision pipeline based on a fine-tuned MobileNetV2 convolutional neural network. Enables rapid disease identification from leaf photographs and provides localized remediation advice in Tamil and English.

- **Agro-Climatic Advisory**  
  Delivers month-by-month, district-specific agronomic recommendations covering land preparation, sowing windows, irrigation frequency, and balanced fertilizer scheduling.

- **Government Schemes Directory**  
  Centralizes information on prominent national and state welfare schemes (PM-KISAN, PMFBY, Kisan Credit Card, and TN state-level benefits) with direct application links and eligibility checklists.

- **District Analytics & Visualizations**  
  Provides interactive visual breakdowns of agro-climatic zones, soil distribution, and rainfall metrics across all 38 districts of Tamil Nadu.

---

## 🛠️ Tech Stack

**Frontend**

| Technology | Purpose |
|---|---|
| Next.js 14 | React framework with App Router |
| Tailwind CSS | Utility-first styling |
| Recharts | Data visualization & charts |
| Axios | HTTP client for API calls |

**Backend**

| Technology | Purpose |
|---|---|
| FastAPI | High-performance Python API framework |
| scikit-learn | Random Forest / Gradient Boosting for yield prediction |
| TensorFlow + Keras | MobileNetV2 CNN for disease image classification |
| Pandas / NumPy | Data processing |

---

## 📁 Project Structure

```
agrivision-tn/
│
├── api/                        # FastAPI backend
│   ├── main.py
│   └── routers/
│       ├── yield_router.py
│       ├── disease_router.py
│       ├── advisory_router.py
│       ├── schemes_router.py
│       └── stats_router.py
│
├── training/                   # ML model training scripts
│   ├── generate_data.py
│   ├── train_yield_model.py
│   └── train_disease_model.py
│
├── datasets/
│   └── tn_districts.py         # All 38 districts data
│
├── models/                     # Auto-generated after training
│   ├── yield_model.pkl
│   ├── disease_model.keras
│   └── disease_classes.json
│
├── frontend/                   # Next.js frontend
│   └── src/
│       ├── app/
│       │   ├── page.js
│       │   ├── yield/page.js
│       │   ├── disease/page.js
│       │   ├── advisory/page.js
│       │   ├── schemes/page.js
│       │   └── dashboard/page.js
│       ├── components/
│       │   └── Navbar.js
│       └── lib/
│           └── api.js
│
├── run_backend.bat
└── run_frontend.bat
```

---

## 🚀 Getting Started

> ⚠️ You need **two terminals open at the same time** — one for backend, one for frontend.

### Prerequisites

| Tool | Version |
|---|---|
| Python | 3.11+ |
| Node.js | 18+ |
| npm | comes with Node.js |

Verify:
```bash
python --version
node --version
npm --version
```

---

### Step 1 — Clone the Repository

```bash
git clone https://github.com/Aditthan-07/agrivision-tn.git
cd agrivision-tn
```

---

### Step 2 — Backend Setup

In **Terminal 1**, install Python dependencies:

```bash
pip install -r api/requirements.txt
```

---

### Step 3 — Train the ML Models

> ⏱️ Only needs to be done once. Takes 2–5 minutes.

```bash
python training/generate_data.py
python training/train_yield_model.py
python training/train_disease_model.py
```

Expected output:
```
✅ Generated 5000 records → datasets/tn_agriculture_data.csv
✅ Champion: GradientBoosting with R²=0.97
✅ Disease model saved → val_accuracy: 0.58
```

---

### Step 4 — Start the Backend Server

```bash
python -m uvicorn api.main:app --reload --port 8000
```

Visit `http://127.0.0.1:8000/docs` to explore the API.

---

### Step 5 — Frontend Setup

Open **Terminal 2**:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000` in your browser. The app is live! 🎉

---

## 🪟 Windows Quick Start

Double-click these batch scripts in order:

| Script | What it does |
|---|---|
| `run_backend.bat` | Installs dependencies, trains models, starts API |
| `run_frontend.bat` | Installs packages and starts Next.js |

---

## 📡 API Reference

Base URL: `http://localhost:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/api/yield/predict` | Predict crop yield & revenue |
| GET | `/api/yield/districts` | List all 38 districts |
| POST | `/api/disease/detect` | Upload leaf image → detect disease |
| POST | `/api/advisory/get` | Get month-wise advisory |
| GET | `/api/schemes/all` | List government schemes |
| GET | `/api/stats/overview` | Dashboard statistics |

---

## 🗺️ Districts Covered

| Zone | Districts |
|---|---|
| 🌊 Delta | Thanjavur, Tiruvarur, Nagapattinam, Mayiladuthurai |
| 🏔️ Western | Coimbatore, Erode, Tiruppur, Nilgiris |
| 🌿 Central | Salem, Namakkal, Karur, Tiruchirappalli, Perambalur, Ariyalur, Pudukkottai |
| ☀️ South | Madurai, Dindigul, Theni, Tirunelveli, Thoothukudi, Kanyakumari, Sivaganga, Ramanathapuram, Virudhunagar, Tenkasi |
| 🏙️ North | Vellore, Tiruvannamalai, Villupuram, Cuddalore, Dharmapuri, Krishnagiri, Kancheepuram, Chengalpattu, Tiruvallur, Chennai, Ranipet, Tirupathur, Kallakurichi |

---

## 🐛 Troubleshooting

<details>
<summary><b>Module not found: Can't resolve '@/components/Navbar'</b></summary>

Create `jsconfig.json` inside `frontend/`:

```json
{
  "compilerOptions": {
    "baseUrl": "src",
    "paths": { "@/*": ["./*"] },
    "ignoreDeprecations": "5.0"
  }
}
```
</details>

<details>
<summary><b>Failed to load SWC binary</b></summary>

```bash
cd frontend
rm -rf node_modules
npm install
```
</details>

<details>
<summary><b>Predict Yield button not responding</b></summary>

Make sure the backend is running on port 8000. Check Terminal 1 for `Application startup complete`.
</details>

<details>
<summary><b>Models not found error</b></summary>

Run all three training scripts in Step 3 before starting the server.
</details>

---

<div align="center">
Made with 🌾 for the farmers of Tamil Nadu
</div>
