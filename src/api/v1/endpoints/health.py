"""
Endpoints de Health (src/api/v1/endpoints/health.py)
Rutas de salud y estado de la aplicación
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from datetime import datetime

from src.core.database import get_db
from src.core.config import get_settings
from src.core.logging import get_logger

logger = get_logger(__name__)

router = APIRouter(
    prefix="/health",
    tags=["health"],
)


@router.get("/status")
async def health_status():
    """
    Verificar el estado básico de la aplicación.
    
    Returns:
        JSON con estado de la aplicación
    """
    return {
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat(),
    }


@router.get("/ready")
async def readiness_check(db: Session = Depends(get_db)):
    """
    Verificar que la aplicación está lista para recibir tráfico.
    Verifica la conexión a base de datos.
    
    Args:
        db: Sesión de base de datos
    
    Returns:
        JSON con estado de disponibilidad
    """
    try:
        # Ejecutar consulta simple para verificar conexión
        db.execute("SELECT 1")
        return {
            "status": "ready",
            "database": "connected",
            "timestamp": datetime.utcnow().isoformat(),
        }
    except Exception as e:
        logger.error(f"Database connection check failed: {str(e)}")
        return {
            "status": "not_ready",
            "database": "disconnected",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat(),
        }


@router.get("/live")
async def liveness_check():
    """
    Verificar que el proceso está vivo (simple ping).
    Útil para Kubernetes liveness probes.
    
    Returns:
        JSON indicando que el proceso está vivo
    """
    return {
        "status": "alive",
        "timestamp": datetime.utcnow().isoformat(),
    }


@router.get("/info")
async def app_info():
    """
    Obtener información de la aplicación.
    
    Returns:
        JSON con información de configuración
    """
    settings = get_settings()
    return {
        "app_name": settings.app_name,
        "environment": settings.environment,
        "debug": settings.debug,
        "version": "0.1.0",
        "database": {
            "url": settings.sqlalchemy_database_url[:50] + "...",  # Ocultar conexión
            "echo": settings.db_echo,
        },
        "jaeger": {
            "enabled": settings.jaeger_enabled,
            "endpoint": settings.jaeger_endpoint,
        },
        "timestamp": datetime.utcnow().isoformat(),
    }
