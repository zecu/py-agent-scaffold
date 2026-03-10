"""
Punto de entrada de la aplicación FastAPI.
Integración completa con OpenTelemetry, base de datos, y arquitectura profesional.

Estructura:
- src/core/: Infraestructura (config, logging, database, monitoring)
- src/api/v1/: Endpoints versionados
- src/schemas/: Validación de datos (Pydantic)
- src/crud/: Acceso a datos
- src/services/: Lógica de negocio
- src/models.py: Modelos SQLAlchemy
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.core.config import get_settings
from src.core.logging import setup_logging, get_logger
from src.core.database import engine, init_db, close_db
from src.core.monitoring import (
    init_telemetry,
    instrument_fastapi,
    instrument_database,
    instrument_requests,
)
from src.api import api_v1_router

# Configuración
settings = get_settings()

# Logging
setup_logging(
    name="py-agent-scaffold",
    level=settings.log_level,
)
logger = get_logger(__name__)


# ===== Lifecycle Events =====
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Maneja el startup y shutdown de la aplicación.
    """
    # STARTUP
    logger.info(f"🚀 Starting {settings.app_name} v0.1.0")
    logger.info(f"   Environment: {settings.environment}")
    logger.info(f"   API URL: http://{settings.api_host}:{settings.api_port}")
    
    # Initialize database
    init_db()
    logger.info("✅ Database initialized")
    
    # Initialize OpenTelemetry
    if settings.jaeger_enabled:
        init_telemetry()
        logger.info(f"✅ OpenTelemetry connected to {settings.jaeger_endpoint}")
    
    yield
    
    # SHUTDOWN
    logger.info("🛑 Shutting down application...")
    close_db()
    logger.info("✅ Database closed")


# ===== FastAPI App =====
app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Professional Python AI Agent Scaffold with FastAPI",
    docs_url="/docs",
    lifespan=lifespan,
)


# ===== Instrumentation =====
instrument_fastapi(app)
if settings.jaeger_enabled:
    instrument_database(engine)
    instrument_requests()


# ===== Include Routers =====
app.include_router(api_v1_router)


# ===== Root Endpoint =====
@app.get("/", tags=["Info"])
def read_root():
    """Información general de la aplicación"""
    return {
        "app": settings.app_name,
        "version": "0.1.0",
        "environment": settings.environment,
        "endpoints": {
            "api": "/api/v1",
            "docs": "/docs",
            "health": "/api/v1/health",
        },
        "features": {
            "opentelemetry": settings.jaeger_enabled,
            "database": True,
            "versioned_api": True,
        },
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
