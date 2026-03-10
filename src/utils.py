"""
Utilidades y helpers para la aplicación.
Funciones comunes reutilizables.
"""

from typing import Any, Optional
from datetime import datetime, timezone
from src.logger import get_logger

logger = get_logger(__name__)


def get_timestamp() -> str:
    """Obtiene timestamp actual en ISO 8601"""
    return datetime.now(timezone.utc).isoformat()


def safe_dict_get(data: dict, key: str, default: Any = None) -> Any:
    """
    Obtiene un valor de un diccionario de forma segura.
    
    Args:
        data: Diccionario
        key: Clave a buscar
        default: Valor por defecto si no existe
        
    Returns:
        El valor encontrado o el default
    """
    try:
        return data.get(key, default)
    except (AttributeError, TypeError):
        logger.warning(f"Cannot access key '{key}' in data")
        return default


def paginate(items: list, page: int = 1, page_size: int = 10) -> dict:
    """
    Pagina una lista de items.
    
    Args:
        items: Lista de items
        page: Número de página (comenzando en 1)
        page_size: Tamaño de cada página
        
    Returns:
        Dict con items, total, página, etc.
    """
    total = len(items)
    total_pages = (total + page_size - 1) // page_size
    
    # Validar página
    if page < 1:
        page = 1
    elif page > total_pages and total_pages > 0:
        page = total_pages
    
    start = (page - 1) * page_size
    end = start + page_size
    
    return {
        "items": items[start:end],
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1,
    }


def format_error(error: Exception, include_trace: bool = False) -> dict:
    """
    Formatea una excepción para respuesta HTTP.
    
    Args:
        error: La excepción
        include_trace: Si incluir el stack trace
        
    Returns:
        Dict con información del error
    """
    result = {
        "error": str(error),
        "type": error.__class__.__name__,
        "timestamp": get_timestamp(),
    }
    
    if include_trace:
        import traceback
        result["trace"] = traceback.format_exc()
    
    return result
