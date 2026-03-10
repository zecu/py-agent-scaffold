"""
Endpoints de Agent (src/api/v1/endpoints/agents.py)
Rutas CRUD para agentes con soporte JWT opcional
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from src.core.database import get_db
from src.core.security import get_current_user_optional
from src.crud import agent_crud
from src.schemas.agent import AgentCreate, AgentUpdate, AgentResponse
from src.core.logging import get_logger

logger = get_logger(__name__)

router = APIRouter(
    prefix="/agents",
    tags=["agents"],
    responses={404: {"description": "Not found"}},
)


@router.post("", response_model=AgentResponse, status_code=status.HTTP_201_CREATED)
async def create_agent(
    agent_in: AgentCreate,
    db: Session = Depends(get_db),
    current_user: Optional[dict] = Depends(get_current_user_optional),
):
    """
    Crear un nuevo agente.
    
    Args:
        agent_in: Datos del agente a crear
        db: Sesión de base de datos
    
    Returns:
        Agente creado
    """
    # Verificar que no exista un agente con el mismo nombre
    existing = agent_crud.get_by_name(db, name=agent_in.name)
    if existing:
        logger.warning(f"Intento de crear agente duplicado: {agent_in.name}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Agent with name '{agent_in.name}' already exists",
        )
    
    agent = agent_crud.create(db, obj_in=agent_in)
    logger.info(f"Agent created: {agent.id} - {agent.name}", extra={"user": current_user.get("sub") if current_user else "anonymous"})
    return agent


@router.get("/{agent_id}", response_model=AgentResponse)
async def get_agent(
    agent_id: int,
    db: Session = Depends(get_db),
):
    """
    Obtener un agente por ID.
    
    Args:
        agent_id: ID del agente
        db: Sesión de base de datos
    
    Returns:
        Datos del agente
    """
    agent = agent_crud.get(db, id=agent_id)
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agent with id {agent_id} not found",
        )
    return agent


@router.get("", response_model=List[AgentResponse])
async def get_agents(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener lista de agentes con paginación.
    
    Args:
        skip: Registros a saltar (default: 0)
        limit: Límite de registros (default: 100, max: 100)
        db: Sesión de base de datos
    
    Returns:
        Lista de agentes
    """
    if limit > 100:
        limit = 100
    agents = agent_crud.get_multi(db, skip=skip, limit=limit)
    return agents


@router.get("/by-name/{name}", response_model=AgentResponse)
async def get_agent_by_name(
    name: str,
    db: Session = Depends(get_db),
):
    """
    Obtener un agente por nombre.
    
    Args:
        name: Nombre del agente
        db: Sesión de base de datos
    
    Returns:
        Datos del agente
    """
    agent = agent_crud.get_by_name(db, name=name)
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agent with name '{name}' not found",
        )
    return agent


@router.get("/status/{status}", response_model=List[AgentResponse])
async def get_agents_by_status(
    status: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener agentes por estado.
    
    Args:
        status: Estado (active, inactive, error)
        skip: Registros a saltar
        limit: Límite de registros
        db: Sesión de base de datos
    
    Returns:
        Lista de agentes con ese estado
    """
    if limit > 100:
        limit = 100
    agents = agent_crud.get_by_status(db, status=status, skip=skip, limit=limit)
    return agents


@router.get("/active", response_model=List[AgentResponse])
async def get_active_agents(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener agentes activos.
    
    Args:
        skip: Registros a saltar
        limit: Límite de registros
        db: Sesión de base de datos
    
    Returns:
        Lista de agentes activos
    """
    if limit > 100:
        limit = 100
    agents = agent_crud.get_active(db, skip=skip, limit=limit)
    return agents


@router.put("/{agent_id}", response_model=AgentResponse)
async def update_agent(
    agent_id: int,
    agent_in: AgentUpdate,
    db: Session = Depends(get_db),
):
    """
    Actualizar un agente.
    
    Args:
        agent_id: ID del agente
        agent_in: Datos a actualizar
        db: Sesión de base de datos
    
    Returns:
        Agente actualizado
    """
    agent = agent_crud.get(db, id=agent_id)
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agent with id {agent_id} not found",
        )
    
    # Si se actualiza el nombre, verificar que no exista otro con ese nombre
    if agent_in.name and agent_in.name != agent.name:
        existing = agent_crud.get_by_name(db, name=agent_in.name)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Agent with name '{agent_in.name}' already exists",
            )
    
    agent = agent_crud.update(db, db_obj=agent, obj_in=agent_in)
    logger.info(f"Agent updated: {agent.id}")
    return agent


@router.delete("/{agent_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_agent(
    agent_id: int,
    db: Session = Depends(get_db),
):
    """
    Eliminar un agente.
    
    Args:
        agent_id: ID del agente
        db: Sesión de base de datos
    """
    agent = agent_crud.delete(db, id=agent_id)
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agent with id {agent_id} not found",
        )
    logger.info(f"Agent deleted: {agent_id}")
