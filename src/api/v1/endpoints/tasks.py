"""
Endpoints de Task (src/api/v1/endpoints/tasks.py)
Rutas CRUD para tareas
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from src.core.database import get_db
from src.crud import task_crud, agent_crud
from src.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from src.core.logging import get_logger

logger = get_logger(__name__)

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
    responses={404: {"description": "Not found"}},
)


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_in: TaskCreate,
    db: Session = Depends(get_db),
):
    """
    Crear una nueva tarea.
    
    Args:
        task_in: Datos de la tarea a crear
        db: Sesión de base de datos
    
    Returns:
        Tarea creada
    
    Raises:
        HTTPException: Si el agente no existe
    """
    # Verificar que el agente existe
    agent = agent_crud.get(db, id=task_in.agent_id)
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agent with id {task_in.agent_id} not found",
        )
    
    task = task_crud.create(db, obj_in=task_in)
    logger.info(f"Task created: {task.id} for agent {task.agent_id}")
    return task


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    """
    Obtener una tarea por ID.
    
    Args:
        task_id: ID de la tarea
        db: Sesión de base de datos
    
    Returns:
        Datos de la tarea
    """
    task = task_crud.get(db, id=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return task


@router.get("", response_model=List[TaskResponse])
async def get_tasks(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener lista de tareas con paginación.
    
    Args:
        skip: Registros a saltar (default: 0)
        limit: Límite de registros (default: 100, max: 100)
        db: Sesión de base de datos
    
    Returns:
        Lista de tareas
    """
    if limit > 100:
        limit = 100
    tasks = task_crud.get_multi(db, skip=skip, limit=limit)
    return tasks


@router.get("/agent/{agent_id}", response_model=List[TaskResponse])
async def get_tasks_by_agent(
    agent_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener tareas de un agente específico.
    
    Args:
        agent_id: ID del agente
        skip: Registros a saltar
        limit: Límite de registros
        db: Sesión de base de datos
    
    Returns:
        Lista de tareas del agente
    """
    # Verificar que el agente existe
    agent = agent_crud.get(db, id=agent_id)
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agent with id {agent_id} not found",
        )
    
    if limit > 100:
        limit = 100
    tasks = task_crud.get_by_agent(db, agent_id=agent_id, skip=skip, limit=limit)
    return tasks


@router.get("/status/{status}", response_model=List[TaskResponse])
async def get_tasks_by_status(
    status: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener tareas por estado.
    
    Args:
        status: Estado (pending, running, completed, failed)
        skip: Registros a saltar
        limit: Límite de registros
        db: Sesión de base de datos
    
    Returns:
        Lista de tareas con ese estado
    """
    if limit > 100:
        limit = 100
    tasks = task_crud.get_by_status(db, status=status, skip=skip, limit=limit)
    return tasks


@router.get("/priority/{priority}", response_model=List[TaskResponse])
async def get_tasks_by_priority(
    priority: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Obtener tareas por prioridad.
    
    Args:
        priority: Nivel de prioridad (0-10)
        skip: Registros a saltar
        limit: Límite de registros
        db: Sesión de base de datos
    
    Returns:
        Lista de tareas con esa prioridad
    """
    if priority < 0 or priority > 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Priority must be between 0 and 10",
        )
    
    if limit > 100:
        limit = 100
    tasks = task_crud.get_by_priority(db, priority=priority, skip=skip, limit=limit)
    return tasks


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_in: TaskUpdate,
    db: Session = Depends(get_db),
):
    """
    Actualizar una tarea.
    
    Args:
        task_id: ID de la tarea
        task_in: Datos a actualizar
        db: Sesión de base de datos
    
    Returns:
        Tarea actualizada
    """
    task = task_crud.get(db, id=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    
    # Si se actualiza el agente, verificar que existe
    if task_in.agent_id and task_in.agent_id != task.agent_id:
        agent = agent_crud.get(db, id=task_in.agent_id)
        if not agent:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Agent with id {task_in.agent_id} not found",
            )
    
    task = task_crud.update(db, db_obj=task, obj_in=task_in)
    logger.info(f"Task updated: {task.id}")
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    """
    Eliminar una tarea.
    
    Args:
        task_id: ID de la tarea
        db: Sesión de base de datos
    """
    task = task_crud.delete(db, id=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    logger.info(f"Task deleted: {task_id}")
