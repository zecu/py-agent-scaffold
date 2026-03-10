"""
Schemas para Agent (src/schemas/agent.py)
Validación de datos de entrada y salida
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class AgentBase(BaseModel):
    """Base schema con campos comunes"""
    name: str = Field(..., min_length=1, max_length=255, description="Nombre único del agente")
    description: Optional[str] = Field(None, max_length=2000, description="Descripción del agente")
    status: str = Field(default="inactive", description="Estado: active, inactive, error")
    config: Optional[str] = Field(None, description="Configuración en JSON")
    is_active: bool = Field(default=False, description="¿Agente activo?")


class AgentCreate(AgentBase):
    """Schema para crear un agente"""
    pass


class AgentUpdate(BaseModel):
    """Schema para actualizar un agente"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[str] = None
    config: Optional[str] = None
    is_active: Optional[bool] = None


class AgentResponse(AgentBase):
    """Schema para respuesta de agente"""
    id: int = Field(..., description="ID único")
    created_at: datetime = Field(..., description="Fecha de creación")
    updated_at: datetime = Field(..., description="Fecha de última actualización")
    
    class Config:
        from_attributes = True  # Pydantic v2
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Mi Agente",
                "description": "Un agente que procesa datos",
                "status": "active",
                "config": '{"model": "gpt-4"}',
                "is_active": True,
                "created_at": "2026-03-10T15:30:00",
                "updated_at": "2026-03-10T15:30:00",
            }
        }
