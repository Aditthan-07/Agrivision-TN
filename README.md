<div align="center">

# AgriVision TN

**Intelligent Crop & Farmer Advisory Platform for Tamil Nadu**

</div>
<p align="center">
  <a href="https://nextjs.org/"><img src="https://img.shields.io/badge/Next.js-16-black?style=flat-square&logo=next.js" alt="Next.js 16" /></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-1.0.0-009688?style=flat-square&logo=fastapi" alt="FastAPI" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+" /></a>
  <a href="https://github.com/Aditthan-07/Agrivision-TN/actions/workflows/ci.yml"><img src="https://github.com/Aditthan-07/Agrivision-TN/actions/workflows/ci.yml/badge.svg" alt="AgriVision TN CI" /></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-2e7d32?style=flat-square" alt="License: MIT" /></a>
</p>

<p align="center">
  <a href="#overview">Overview</a> &nbsp;•&nbsp;
  <a href="#key-features">Key Features</a> &nbsp;•&nbsp;
  <a href="#system-architecture">Architecture</a> &nbsp;•&nbsp;
  <a href="#tech-stack">Tech Stack</a> &nbsp;•&nbsp;
  <a href="#getting-started">Getting Started</a> &nbsp;•&nbsp;
  <a href="#api-reference">API Reference</a> &nbsp;•&nbsp;
  <a href="#districts-covered">Districts</a>
</p>

---

## Overview

**AgriVision TN** is an end-to-end precision agriculture and decision-support platform engineered for Tamil Nadu's farming ecosystem. By combining localized soil classifications, seasonal precipitation trends, and historical crop data with machine learning, the system provides farmers and agricultural officers with timely, data-backed insights.

From forecasting harvest yields and diagnosing crop leaf pathologies to delivering agro-climatic seasonal advisories and centralizing state welfare schemes, AgriVision TN unifies modern agricultural intelligence across all **38 districts**.

---

## Key Features

- **Predictive Yield Forecasting**  
  Uses Gradient Boosting and Random Forest regression ($R^2 \approx 0.97$) calibrated on Tamil Nadu agricultural records to forecast crop production in metric tonnes and estimate gross earnings (₹) based on district, soil characteristics, land area, and rainfall.

- **Computer Vision Leaf Diagnostics**  
  Utilizes a fine-tuned MobileNetV2 CNN to detect crop foliar diseases from uploaded field images, delivering prompt diagnostic classifications and bilingual (Tamil & English) treatment recommendations.

- **Localized Agro-Climatic Advisory**  
  Generates district-tailored, seasonal schedules detailing optimal sowing windows, irrigation intervals, and balanced NPK fertilizer management.

- **Unified Welfare Schemes Portal**  
  Curates major central and Tamil Nadu agricultural initiatives (PM-KISAN, PMFBY, KCC, and state subsidies) with direct portal links and criteria checklists.

- **Regional Analytics & Mapping**  
  Presents interactive visual distributions of agro-climatic zones, soil classifications, and historical rainfall patterns across all 38 districts of Tamil Nadu.

---

## System Architecture

```text
┌──────────────────────────────────────────────────────────────────┐
│                   Web Client (Next.js 16 / React 18)             │
│        Tailwind CSS  •  Recharts Visualizations  •  Lucide UI    │
└─────────────────────────────────┬────────────────────────────────┘
                                  │ HTTP / REST (JSON & Multipart)
                                  ▼
┌──────────────────────────────────────────────────────────────────┐
│                  Application API (FastAPI / Uvicorn)             │
│          Pydantic Schemas  •  CORS Handler  •  Static Files      │
└──────────────┬──────────────────┬─────────────────┬──────────────┘
               │                  │                 │
               ▼                  ▼                 ▼
 ┌────────────────────────┐ ┌───────────────┐ ┌────────────────────┐
 │ Yield Predictor Engine │ │ Leaf Analysis │ │ Regional Knowledge │
 │ Random Forest / GBDT   │ │ MobileNetV2   │ │ 38 Districts DB    │
 │ scikit-learn (R²≈0.97) │ │ Deep CNN      │ │ Seasonal Advisory  │
 └────────────────────────┘ └───────────────┘ └────────────────────┘
```

---

## Tech Stack

| Domain | Core Stack | Functionality |
|---|---|---|
| **Frontend Client** | Next.js 16, React 18, Tailwind CSS, Recharts | Responsive App Router interface, dynamic data charts, and Lucide UI |
| **Backend Service** | FastAPI, Uvicorn, Pydantic | High-performance asynchronous REST API with OpenAPI validation |
| **Machine Learning** | scikit-learn, TensorFlow, Keras (MobileNetV2) | Ensemble crop yield modeling ($R^2 \approx 0.97$) and leaf disease vision inference |
| **Data Processing** | Pandas, NumPy, Pillow | Agro-climatic dataset pipelines, feature scaling, and leaf image transforms |

---

## Project Structure

```text
AgriVision-TN/
├── api/                   # FastAPI backend service, schemas, and REST routers
│   ├── routers/           # Domain endpoints: yield, disease, advisory, schemes, stats
│   └── main.py            # Application entrypoint, CORS, and static mount
├── frontend/              # Next.js 16 frontend web client
│   └── src/app/           # App Router pages: advisory, dashboard, disease, schemes, yield
├── datasets/              # Tamil Nadu agricultural datasets & 38 district profiles
├── models/                # Serialized model weights (.pkl, .keras) and class indices
├── tests/                 # FastAPI endpoint & validation test suite (pytest)
└── training/              # Data synthesis and model training pipelines
```

---

## Getting Started

### Prerequisites

| Runtime | Version | Verification Command |
|---|---|---|
| **Python** | 3.11+ | `python --version` |
| **Node.js** | 18.x+ (with `npm`) | `node -v && npm -v` |

---

### Quick Launch (Windows)

Preconfigured batch scripts automate dependency installation, ML model training, and service startup:

```cmd
:: Terminal 1: Prepare environment, train ML models, and start FastAPI (http://localhost:8000)
run_backend.bat

:: Terminal 2: Install UI dependencies and start Next.js dev server (http://localhost:3000)
run_frontend.bat
```

---

### Manual Installation

#### 1. Clone & Workspace Setup
```bash
git clone https://github.com/Aditthan-07/AgriVision-TN.git
cd AgriVision-TN
```

#### 2. Backend API & Model Pipelines
Initialize dependencies, synthesize regional records, and generate model weights:

```bash
# Install Python packages
pip install -r api/requirements.txt

# Generate dataset and train ML models (run once)
python training/generate_data.py
python training/train_yield_model.py
python training/train_disease_model.py

# Launch FastAPI backend service
python -m uvicorn api.main:app --reload --port 8000

# Run backend API test suite
python -m pytest tests -v
```
*Interactive OpenAPI documentation will be accessible at `http://127.0.0.1:8000/docs`.*

#### 3. Frontend Web Interface
In a separate terminal, install packages and start the Next.js development server:

```bash
cd frontend
npm install
npm run dev
```
*Dashboard will be accessible at `http://localhost:3000`.*

---

## API Reference

The FastAPI backend exposes RESTful endpoints with automatic schema validation and interactive documentation at `http://127.0.0.1:8000/docs`.

| Method | Endpoint | Description | Request / Payload |
|---|---|---|---|
| `GET` | `/health` | Service health check and status check | None |
| `POST` | `/api/yield/predict` | Predicts crop yield (tonnes) and revenue (₹) | JSON (`district`, `crop`, `area`, `soil`, `rainfall`) |
| `GET` | `/api/yield/districts` | Retrieves list of all 38 supported districts | None |
| `POST` | `/api/disease/detect` | Classifies leaf disease via MobileNetV2 CNN | Multipart `image` file |
| `POST` | `/api/advisory/get` | Returns monthly agronomic advisories | JSON (`district`, `month`, `crop`) |
| `GET` | `/api/schemes/all` | Lists central & Tamil Nadu farmer welfare schemes | None |
| `GET` | `/api/stats/overview` | Aggregates metrics for the analytics dashboard | None |
| `GET` | `/api/stats/district/{district_name}` | Fetches agro-climatic metrics for a specific TN district | Path (`district_name`) |
| `GET` | `/api/stats/all-districts` | Lists all 38 districts with soil, zone, and crop profiles | None |

---

## Districts Covered

AgriVision TN provides localized models and datasets covering all **38 administrative districts** of Tamil Nadu across 5 major agro-climatic zones:

| Agro-Climatic Zone | Count | Districts Included |
|---|:---:|---|
| **Cauvery Delta** | 4 | Thanjavur, Tiruvarur, Nagapattinam, Mayiladuthurai |
| **Western Zone** | 4 | Coimbatore, Erode, Tiruppur, Nilgiris |
| **Central Zone** | 7 | Salem, Namakkal, Karur, Tiruchirappalli, Perambalur, Ariyalur, Pudukkottai |
| **Southern Zone** | 10 | Madurai, Dindigul, Theni, Tirunelveli, Thoothukudi, Kanyakumari, Sivaganga, Ramanathapuram, Virudhunagar, Tenkasi |
| **North Eastern Zone** | 13 | Vellore, Tiruvannamalai, Villupuram, Cuddalore, Dharmapuri, Krishnagiri, Kancheepuram, Chengalpattu, Tiruvallur, Chennai, Ranipet, Tirupathur, Kallakurichi |

---

## Verification

Run the automated backend API test suite cleanly from the repository root (covering yield prediction, case-insensitive district stats, upload guards, and welfare schemes):

```bash
python -m pytest tests -v
```

---

## License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

<p align="center">
  <sub>Developed by <a href="https://github.com/Aditthan-07">Aditthan-07</a> • Dedicated to advancing precision agriculture in Tamil Nadu</sub>
</p>
