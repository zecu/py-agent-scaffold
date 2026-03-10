"""
Core module - Configuración y utilidades centrales

Includes:
- config: Configuración de la aplicación
- database: Gestión de base de datos
- logging: Sistema de logging
- monitoring: OpenTelemetry + Jaeger
- security: Autenticación JWT
"""

from src.core.config import get_settings, Settings
from src.core.database import engine, SessionLocal, Base, get_db, init_db, close_db
from src.core.logging import setup_logging, get_logger
from src.core.security import (
    create_access_token,
    create_refresh_token,
    verify_token,
    hash_password,
    verify_password,
    get_current_user,
    get_current_user_optional,
)

__all__ = [
    "get_settings",
    "Settings",
    "engine",
    "SessionLocal",
    "Base",
    "get_db",
    "init_db",
    "close_db",
    "setup_logging",
    "get_logger",
    "create_access_token",
    "create_refresh_token",
    "verify_token",
    "hash_password",
    "verify_password",
    "get_current_user",
    "get_current_user_optional",
]
