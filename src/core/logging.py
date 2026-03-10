"""
Logging centralizado (src/core/logging.py)
Soporta JSON y formato texto plano
"""

import logging
import json
import sys
from datetime import datetime
from typing import Any


class JSONFormatter(logging.Formatter):
    """Formateador que emite logs en formato JSON"""

    def format(self, record: logging.LogRecord) -> str:
        """Convierte un LogRecord a JSON"""
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Agregar excepciones si las hay
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        # Agregar campos extra si vienen en el record
        if hasattr(record, "extra_fields") and isinstance(record.extra_fields, dict):
            log_data.update(record.extra_fields)

        return json.dumps(log_data, ensure_ascii=False)


def setup_logging(
    name: str = "py-agent-scaffold",
    level: str = "INFO",
    format_type: str = "json",
) -> logging.Logger:
    """
    Configura el logging para toda la aplicación.

    Args:
        name: Nombre del logger
        level: Nivel de logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        format_type: "json" para JSON, "text" para texto plano

    Returns:
        Logger configurado
    """
    logger = logging.getLogger(name)
    logger.setLevel(level.upper())

    # Limpiar handlers existentes
    logger.handlers.clear()

    # Crear handler para stderr
    handler = logging.StreamHandler(sys.stderr)
    handler.setLevel(level.upper())

    # Aplicar formateador según el tipo
    if format_type.lower() == "json":
        formatter = JSONFormatter()
    else:
        formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)s - %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

    handler.setFormatter(formatter)
    logger.addHandler(handler)

    # Evitar propagación duplicada
    logger.propagate = False

    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Obtiene un logger para un módulo.

    Args:
        name: Generalmente __name__ del módulo

    Returns:
        Logger del módulo
    """
    return logging.getLogger(name)
