"""
API v1 router setup
"""

from fastapi import APIRouter
from src.api.v1.endpoints import agents_router, tasks_router, health_router, auth_router

# Crear router principal para v1
api_v1_router = APIRouter(prefix="/api/v1")

# Incluir todos los subrouters
api_v1_router.include_router(auth_router)
api_v1_router.include_router(agents_router)
api_v1_router.include_router(tasks_router)
api_v1_router.include_router(health_router)

__all__ = ["api_v1_router"]
