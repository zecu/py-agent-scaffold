"""
CRUD operations (src/crud/__init__.py)
Exportar instancias CRUD para uso en endpoints y servicios
"""

from src.crud.agent import agent_crud
from src.crud.task import task_crud

__all__ = ["agent_crud", "task_crud"]
