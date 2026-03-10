"""
API endpoints (src/api/v1/endpoints/__init__.py)
Exportar todos los routers
"""

from src.api.v1.endpoints.agents import router as agents_router
from src.api.v1.endpoints.tasks import router as tasks_router
from src.api.v1.endpoints.health import router as health_router
from src.api.v1.endpoints.auth import router as auth_router

__all__ = ["agents_router", "tasks_router", "health_router", "auth_router"]
