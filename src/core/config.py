"""
Configuración de la aplicación (src/core/config.py)
Centraliza todas las variables de entorno y configuración
"""

import os
from functools import lru_cache
from typing import Literal
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Configuración de la aplicación usando Pydantic.
    Las variables se cargan desde el archivo .env o variables de entorno.
    
    Ejemplos de acceso:
        settings = get_settings()
        settings.APP_NAME
        settings.DATABASE_URL
        settings.jaeger_endpoint
    """

    # ===== Información de la Aplicación =====
    APP_NAME: str = "Python Agent Scaffold"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: Literal["development", "staging", "production"] = "development"
    DEBUG: bool = False

    # ===== FastAPI =====
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_DOCS_URL: str = "/docs"
    API_OPENAPI_URL: str = "/openapi.json"

    # ===== Base de Datos =====
    DATABASE_URL: str = "mysql://root:root@db:3306/agent_db"
    DATABASE_ECHO: bool = False  # Log SQL si está en DEBUG
    DATABASE_POOL_SIZE: int = 10
    DATABASE_MAX_OVERFLOW: int = 20
    DATABASE_POOL_TIMEOUT: int = 30
    DATABASE_POOL_RECYCLE: int = 3600  # Reciclar conexiones cada hora

    # ===== Alembic =====
    ALEMBIC_SQLALCHEMY_URL: str = ""  # Se hereda de DATABASE_URL
    ALEMBIC_SCRIPT_LOCATION: str = "alembic"

    # ===== JWT / Seguridad =====
    JWT_ENABLED: bool = False  # Cambiar a True para requerir JWT
    JWT_SECRET_KEY: str = "your-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24
    JWT_REFRESH_EXPIRATION_DAYS: int = 7

    # ===== OpenTelemetry / Jaeger =====
    JAEGER_ENABLED: bool = True
    JAEGER_HOST: str = "localhost"
    JAEGER_PORT: int = 4317
    OTEL_BATCH_SIZE: int = 128
    OTEL_EXPORT_INTERVAL: int = 5000  # milliseconds

    # ===== FastMCP =====
    MCP_SERVER_NAME: str = "Agente-Scaffold"
    MCP_ENABLED: bool = True

    # ===== Logging =====
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"  # "json" o "text"

    # ===== CORS =====
    CORS_ORIGINS: list[str] = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list[str] = ["*"]
    CORS_ALLOW_HEADERS: list[str] = ["*"]

    class Config:
        """Configuración de Pydantic Settings"""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

    @property
    def jaeger_endpoint(self) -> str:
        """Construye el endpoint de Jaeger"""
        return f"http://{self.JAEGER_HOST}:{self.JAEGER_PORT}"

    @property
    def is_production(self) -> bool:
        """Verifica si está en producción"""
        return self.ENVIRONMENT == "production"

    @property
    def is_development(self) -> bool:
        """Verifica si está en desarrollo"""
        return self.ENVIRONMENT == "development"

    @property
    def sqlalchemy_database_url(self) -> str:
        """URL de base de datos para SQLAlchemy"""
        return self.DATABASE_URL


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Obtiene la configuración singleton.
    Cacheado para evitar relectura del .env
    
    Uso:
        settings = get_settings()
    """
    return Settings()
