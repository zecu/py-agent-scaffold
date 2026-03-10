"""
Schemas para Task (src/schemas/task.py)
Validación de datos de entrada y salida
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    """Base schema con campos comunes"""
    agent_id: int = Field(..., description="ID del agente propietario")
    title: str = Field(..., min_length=1, max_length=255, description="Título de la tarea")
    description: Optional[str] = Field(None, max_length=2000, description="Descripción detallada")
    status: str = Field(default="pending", description="Estado: pending, running, completed, failed")
    priority: int = Field(default=0, ge=0, le=10, description="Prioridad (0-10)")
    result: Optional[str] = Field(None, description="Resultado de la ejecución")


class TaskCreate(TaskBase):
    """Schema para crear una tarea"""
    pass


class TaskUpdate(BaseModel):
    """Schema para actualizar una tarea"""
    agent_id: Optional[int] = None
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[str] = None
    priority: Optional[int] = Field(None, ge=0, le=10)
    result: Optional[str] = None


class TaskResponse(TaskBase):
    """Schema para respuesta de tarea"""
    id: int = Field(..., description="ID único")
    created_at: datetime = Field(..., description="Fecha de creación")
    updated_at: datetime = Field(..., description="Fecha de última actualización")
    
    class Config:
        from_attributes = True  # Pydantic v2
        json_schema_extra = {
            "example": {
                "id": 1,
                "agent_id": 1,
                "title": "Procesar datos",
                "description": "Procesar datos del archivo CSV",
                "status": "completed",
                "priority": 5,
                "result": '{"rows_processed": 1000}',
                "created_at": "2026-03-10T15:30:00",
                "updated_at": "2026-03-10T15:35:00",
            }
        }
