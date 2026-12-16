from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import examples, health
from app.core.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()
    application = FastAPI(title=settings.app_name, version="0.1.0", description="EA Digital starter API.", docs_url="/docs" if settings.app_env != "production" else None, redoc_url=None)
    if settings.allowed_origins:
        application.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=False, allow_methods=["GET", "POST", "OPTIONS"], allow_headers=["Content-Type", "Authorization"])
    application.include_router(health.router)
    application.include_router(examples.router, prefix=settings.api_prefix)
    return application


app = create_app()
