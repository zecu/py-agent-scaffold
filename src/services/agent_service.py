"""
Servicios de negocio para Agent (src/services/agent_service.py)
Lógica de negocio separada de endpoints
"""

from sqlalchemy.orm import Session
from typing import Optional, List
import json

from src.crud import agent_crud
from src.models import Agent
from src.schemas.agent import AgentCreate, AgentUpdate
from src.core.logging import get_logger

logger = get_logger(__name__)


class AgentService:
    """
    Servicio de negocio para Agent.
    Encapsula la lógica de negocio de agentes.
    
    Ejemplos:
        ```python
        service = AgentService()
        
        # Crear agente
        agent = service.create_agent(db, agent_data)
        
        # Obtener con validaciones
        agent = service.get_agent(db, agent_id)
        
        # Actualizar configuración
        service.update_agent_config(db, agent_id, new_config)
        ```
    """
    
    def create_agent(self, db: Session, agent_in: AgentCreate) -> Agent:
        """
        Crear un nuevo agente con validaciones de negocio.
        
        Args:
            db: Sesión de base de datos
            agent_in: Datos del agente
        
        Returns:
            Agente creado
        """
        logger.info(f"Creating agent: {agent_in.name}")
        agent = agent_crud.create(db, obj_in=agent_in)
        logger.info(f"Agent created successfully: {agent.id}")
        return agent
    
    def get_agent(self, db: Session, agent_id: int) -> Optional[Agent]:
        """
        Obtener un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
        
        Returns:
            Agente o None
        """
        return agent_crud.get(db, id=agent_id)
    
    def get_agent_by_name(self, db: Session, name: str) -> Optional[Agent]:
        """
        Obtener un agente por nombre.
        
        Args:
            db: Sesión de base de datos
            name: Nombre del agente
        
        Returns:
            Agente o None
        """
        return agent_crud.get_by_name(db, name=name)
    
    def list_agents(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[Agent]:
        """
        Listar agentes con paginación.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Límite de registros
        
        Returns:
            Lista de agentes
        """
        return agent_crud.get_multi(db, skip=skip, limit=limit)
    
    def list_active_agents(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[Agent]:
        """
        Listar solo agentes activos.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Límite de registros
        
        Returns:
            Lista de agentes activos
        """
        return agent_crud.get_active(db, skip=skip, limit=limit)
    
    def update_agent(
        self, db: Session, agent_id: int, agent_in: AgentUpdate
    ) -> Optional[Agent]:
        """
        Actualizar un agente con validaciones.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
            agent_in: Datos a actualizar
        
        Returns:
            Agente actualizado o None
        """
        agent = agent_crud.get(db, id=agent_id)
        if not agent:
            logger.warning(f"Agent not found: {agent_id}")
            return None
        
        logger.info(f"Updating agent: {agent_id}")
        agent = agent_crud.update(db, db_obj=agent, obj_in=agent_in)
        logger.info(f"Agent updated: {agent_id}")
        return agent
    
    def delete_agent(self, db: Session, agent_id: int) -> Optional[Agent]:
        """
        Eliminar un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
        
        Returns:
            Agente eliminado o None
        """
        logger.info(f"Deleting agent: {agent_id}")
        agent = agent_crud.delete(db, id=agent_id)
        if agent:
            logger.info(f"Agent deleted: {agent_id}")
        return agent
    
    def update_agent_config(
        self, db: Session, agent_id: int, config: dict
    ) -> Optional[Agent]:
        """
        Actualizar la configuración JSON de un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
            config: Diccionario de configuración
        
        Returns:
            Agente actualizado o None
        """
        agent = agent_crud.get(db, id=agent_id)
        if not agent:
            return None
        
        try:
            config_json = json.dumps(config)
            update_data = AgentUpdate(config=config_json)
            agent = agent_crud.update(db, db_obj=agent, obj_in=update_data)
            logger.info(f"Agent config updated: {agent_id}")
            return agent
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON config for agent {agent_id}: {str(e)}")
            raise
    
    def activate_agent(self, db: Session, agent_id: int) -> Optional[Agent]:
        """
        Activar un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
        
        Returns:
            Agente actualizado o None
        """
        agent = agent_crud.get(db, id=agent_id)
        if not agent:
            return None
        
        update_data = AgentUpdate(is_active=True, status="active")
        agent = agent_crud.update(db, db_obj=agent, obj_in=update_data)
        logger.info(f"Agent activated: {agent_id}")
        return agent
    
    def deactivate_agent(self, db: Session, agent_id: int) -> Optional[Agent]:
        """
        Desactivar un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
        
        Returns:
            Agente actualizado o None
        """
        agent = agent_crud.get(db, id=agent_id)
        if not agent:
            return None
        
        update_data = AgentUpdate(is_active=False, status="inactive")
        agent = agent_crud.update(db, db_obj=agent, obj_in=update_data)
        logger.info(f"Agent deactivated: {agent_id}")
        return agent


# Instancia global del servicio
agent_service = AgentService()
