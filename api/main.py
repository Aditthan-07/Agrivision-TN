from pathlib import Path
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api.routers import yield_router, disease_router, advisory_router, schemes_router, stats_router

app = FastAPI(
    title="AgriVision TN API",
    description="Smart Crop & Farmer Advisory System for Tamil Nadu",
    version="1.0.0",
)

frontend_url = os.getenv("FRONTEND_URL", "")
allowed_origins = [url.strip() for url in frontend_url.split(",") if url.strip()] if frontend_url else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=bool(frontend_url and allowed_origins != ["*"]),
    allow_methods=["*"],
    allow_headers=["*"],
)

STATIC_DIR = Path(__file__).resolve().parents[1] / "static"
(STATIC_DIR / "uploads").mkdir(parents=True, exist_ok=True)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

app.include_router(yield_router.router, prefix="/api/yield", tags=["Yield Prediction"])
app.include_router(disease_router.router, prefix="/api/disease", tags=["Disease Detection"])
app.include_router(advisory_router.router, prefix="/api/advisory", tags=["Farming Advisory"])
app.include_router(schemes_router.router, prefix="/api/schemes", tags=["Government Schemes"])
app.include_router(stats_router.router, prefix="/api/stats", tags=["District Stats"])

@app.get("/")
def root():
    return {
        "status": "online",
        "service": "AgriVision TN – Smart Farmer Advisory System",
        "version": "1.0.0",
        "districts_covered": 38,
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AgriVision TN API",
        "version": "1.0.0",
    }

