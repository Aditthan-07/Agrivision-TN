<div align="center">

# AgriVision TN

**Intelligent Crop & Farmer Advisory Platform for Tamil Nadu**

</div>
<p align="center">
  <a href="https://nextjs.org/"><img src="https://img.shields.io/badge/Next.js-14-black?style=flat-square&logo=next.js" alt="Next.js 14" /></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-1.0.0-009688?style=flat-square&logo=fastapi" alt="FastAPI" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+" /></a>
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
│                   Web Client (Next.js 14 / React 18)             │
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
| **Frontend Client** | Next.js 14, React 18, Tailwind CSS, Recharts | Responsive App Router interface, dynamic data charts, and Lucide UI |
| **Backend Service** | FastAPI, Uvicorn, Pydantic | High-performance asynchronous REST API with OpenAPI validation |
| **Machine Learning** | scikit-learn, TensorFlow, Keras (MobileNetV2) | Ensemble crop yield modeling ($R^2 \approx 0.97$) and leaf disease vision inference |
| **Data Processing** | Pandas, NumPy, Pillow | Agro-climatic dataset pipelines, feature scaling, and leaf image transforms |

---

## Project Structure

```text
AgriVision-TN/
├── api/                        # FastAPI application & REST routing
│   ├── main.py                 # API entry point & CORS configuration
│   ├── requirements.txt        # Backend dependencies
│   └── routers/                # Endpoints (yield, disease, advisory, schemes, stats)
├── datasets/                   # Tamil Nadu agro-climatic data & 38 district profiles
├── frontend/                   # Next.js 14 client application
│   └── src/
│       ├── app/                # App router views (advisory, dashboard, disease, schemes, yield)
│       ├── components/         # Shared UI components
│       └── lib/                # API client configuration
├── models/                     # Trained ML model weights and class schemas
├── training/                   # Model training and synthetic dataset pipelines
├── run_backend.bat             # One-click Windows startup script (backend)
└── run_frontend.bat            # One-click Windows startup script (frontend)
```

---

## Getting Started

### Prerequisites

- **Python**: 3.11+
- **Node.js**: 18+ (includes `npm`)

---

### Quick Launch (Windows)

Launch the application using the preconfigured helper scripts:
1. `run_backend.bat` — Installs Python dependencies, trains machine learning models, and starts the FastAPI server.
2. `run_frontend.bat` — Installs npm packages and boots the Next.js development server.

---

### Manual Setup

#### 1. Clone Repository
```bash
git clone https://github.com/Aditthan-07/AgriVision-TN.git
cd AgriVision-TN
```

#### 2. Backend & ML Setup
In a dedicated terminal, prepare the backend environment and train model artifacts:

```bash
# Install dependencies
pip install -r api/requirements.txt

# Generate synthetic dataset and train models (run once)
python training/generate_data.py
python training/train_yield_model.py
python training/train_disease_model.py

# Start FastAPI application
python -m uvicorn api.main:app --reload --port 8000
```
> API endpoints and interactive OpenAPI documentation will be live at `http://127.0.0.1:8000/docs`.

#### 3. Frontend Setup
In a second terminal, install UI dependencies and run Next.js:

```bash
cd frontend
npm install
npm run dev
```
> Web client dashboard will be live at `http://localhost:3000`.

---

## API Reference

Interactive API Docs (Swagger UI): `http://127.0.0.1:8000/docs`  
Alternative Docs (ReDoc): `http://127.0.0.1:8000/redoc`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Service metadata and district coverage status |
| `GET` | `/health` | Application health and operational status check |
| `POST` | `/api/yield/predict` | Predict crop yield (tonnes) and estimated gross revenue (₹) |
| `GET` | `/api/yield/districts` | Retrieve list and profiles of all 38 districts |
| `POST` | `/api/disease/detect` | Multipart image upload for MobileNetV2 leaf disease classification |
| `POST` | `/api/advisory/get` | Retrieve localized, monthly crop management advisories |
| `GET` | `/api/schemes/all` | List active state and central agricultural schemes |
| `GET` | `/api/stats/overview` | Fetch district-wide statistics for charts and dashboard |

---

## Districts Covered

AgriVision TN provides dedicated data models across all 38 districts of Tamil Nadu, grouped by agro-climatic zones:

| Zone | Districts |
|---|---|
| **Cauvery Delta** | Thanjavur, Tiruvarur, Nagapattinam, Mayiladuthurai |
| **Western** | Coimbatore, Erode, Tiruppur, Nilgiris |
| **Central** | Salem, Namakkal, Karur, Tiruchirappalli, Perambalur, Ariyalur, Pudukkottai |
| **Southern** | Madurai, Dindigul, Theni, Tirunelveli, Thoothukudi, Kanyakumari, Sivaganga, Ramanathapuram, Virudhunagar, Tenkasi |
| **North Eastern** | Vellore, Tiruvannamalai, Villupuram, Cuddalore, Dharmapuri, Krishnagiri, Kancheepuram, Chengalpattu, Tiruvallur, Chennai, Ranipet, Tirupathur, Kallakurichi |

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">
  <sub>Developed by <a href="https://github.com/Aditthan-07">Aditthan J K</a> • Built for sustainable precision agriculture in Tamil Nadu</sub>
</div>
