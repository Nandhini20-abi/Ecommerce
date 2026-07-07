from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.core.middleware import TelemetryAndRateLimitingMiddleware
from app.api.v1.auth import auth_router
from app.api.v1.product_variants import variant_router
from app.api.v1.brands import brand_router
from app.api.v1.categories import category_router
from app.api.v1.products import product_router

# Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="CommerceX Engine Core",
    version="1.0.0.2026",
    description="Enterprise Headless Engine Core Orchestration System Pipeline",
    docs_url="/docs",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(TelemetryAndRateLimitingMiddleware)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(product_router)
app.include_router(brand_router)
app.include_router(category_router)
app.include_router(variant_router)


@app.get("/health", tags=["Telemetry Monitoring Diagnostics"])
def perform_health_check():
    return {
        "status": "ONLINE",
        "timestamp_epoch": 1772323200
    }