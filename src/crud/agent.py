"""
CRUD para Agent (src/crud/agent.py)
Operaciones de base de datos específicas para agentes
"""

from sqlalchemy.orm import Session
from typing import Optional, List
from src.models import Agent
from src.schemas.agent import AgentCreate, AgentUpdate
from src.crud.base import CRUDBase


class CRUDAgent(CRUDBase[Agent, AgentCreate, AgentUpdate]):
    """
    Operaciones CRUD específicas para Agent.
    
    Ejemplos:
        ```python
        agent_crud = CRUDAgent(Agent)
        
        # Crear agente
        new_agent = agent_crud.create(
            db, 
            obj_in=AgentCreate(name="Mi Agente", is_active=True)
        )
        
        # Obtener por nombre
        agent = agent_crud.get_by_name(db, name="Mi Agente")
        
        # Obtener activos
        active = agent_crud.get_active(db)
        ```
    """
    
    def get_by_name(self, db: Session, name: str) -> Optional[Agent]:
        """
        Obtener agente por nombre.
        
        Args:
            db: Sesión de base de datos
            name: Nombre del agente
        
        Returns:
            Agente encontrado o None
        """
        return db.query(self.model).filter(self.model.name == name).first()
    
    def get_active(self, db: Session, skip: int = 0, limit: int = 100) -> List[Agent]:
        """
        Obtener agentes activos.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Número máximo de registros
        
        Returns:
            Lista de agentes activos
        """
        return (
            db.query(self.model)
            .filter(self.model.is_active == True)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_status(
        self, db: Session, status: str, skip: int = 0, limit: int = 100
    ) -> List[Agent]:
        """
        Obtener agentes por estado.
        
        Args:
            db: Sesión de base de datos
            status: Estado (active, inactive, error)
            skip: Registros a saltar
            limit: Número máximo de registros
        
        Returns:
            Lista de agentes con ese estado
        """
        return (
            db.query(self.model)
            .filter(self.model.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )


# Instancia global
agent_crud = CRUDAgent(Agent)
