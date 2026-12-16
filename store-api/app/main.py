from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.db import check_database
from app.routes.admin import router as admin_router
from app.routes.catalog import router as catalog_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.2.0",
    description="ELITEAXIS GLOBAL digital commerce API foundation.",
    docs_url="/docs" if settings.app_env != "production" else None,
    redoc_url=None,
)

app.include_router(catalog_router)
app.include_router(admin_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "Idempotency-Key"],
)


@app.get("/", tags=["service"])
def root():
    return {"service": settings.app_name, "version": "0.2.0", "status": "foundation"}


@app.get("/health", tags=["operations"])
def health():
    return {"status": "ok"}


@app.get("/ready", tags=["operations"])
def readiness():
    try:
        connected = check_database()
    except Exception:
        connected = False
    if not connected:
        raise HTTPException(status_code=503, detail="Database is not configured or unavailable")
    return {"status": "ready", "database": "connected"}
