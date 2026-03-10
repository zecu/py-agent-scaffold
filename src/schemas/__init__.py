"""
Pydantic Schemas (src/schemas/__init__.py)
Esquemas para validación de requests y responses
"""

from .agent import AgentCreate, AgentUpdate, AgentResponse
from .task import TaskCreate, TaskUpdate, TaskResponse

__all__ = [
    "AgentCreate",
    "AgentUpdate", 
    "AgentResponse",
    "TaskCreate",
    "TaskUpdate",
    "TaskResponse",
]

