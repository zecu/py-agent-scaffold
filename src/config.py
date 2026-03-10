"""
Configuración centralizada de la aplicación.
Carga variables de entorno y proporciona valores por defecto.
"""

import os
from functools import lru_cache
from typing import Literal
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Configuración de la aplicación usando Pydantic.
    Las variables se cargan desde el archivo .env o variables de entorno.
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

    # ===== Base de Datos =====
    DATABASE_URL: str = "mysql://root:root@db:3306/agent_db"
    DATABASE_POOL_SIZE: int = 10
    DATABASE_MAX_OVERFLOW: int = 20
    DATABASE_POOL_TIMEOUT: int = 30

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


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Obtiene la configuración singleton.
    Cacheado para evitar relectura del .env
    """
    return Settings()
